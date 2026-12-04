"""2.65 : coupe-porteuse devant le décodeur EasyPal (porteuses brouilleuses effacées, pilotes protégés)."""
import os
import sys
import tempfile
import unittest

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import qrmfilter  # noqa: E402


def _signal(qrm_hz=(), qrm_db=0.0, snr=12.0, seed=1, mode=1, qam=1):
    import hamdrm
    rng = np.random.default_rng(seed)
    p = hamdrm.make_params("F4GOP", mode=mode, bandwidth=1, qam=qam, protection=0)
    x = hamdrm.tx_file(rng.integers(0, 256, 6000, dtype=np.uint8).tobytes(), "essai", "jpg", p).astype(float)
    fs = 48000
    x = np.concatenate([np.zeros(fs), x, np.zeros(2 * fs)])
    t = np.arange(len(x)) / fs
    sp = np.mean(x[fs:-2 * fs] ** 2)
    n = rng.standard_normal(len(x))
    F = np.fft.rfft(n)
    f = np.fft.rfftfreq(len(n), 1 / fs)
    F[(f < 300) | (f > 2800)] *= 0.3
    n = np.fft.irfft(F, len(n))
    n *= np.sqrt(sp / 10 ** (snr / 10) / np.mean(n ** 2))
    y = x + n
    for fq in qrm_hz:
        y += np.sqrt(2 * sp * 10 ** (qrm_db / 10)) * np.sin(2 * np.pi * fq * t + rng.uniform(0, 6))
    return (y / (np.max(np.abs(y)) * 1.2)).astype(np.float32)


class CoupePorteuse(unittest.TestCase):
    def setUp(self):
        import hamdrm
        if not hamdrm.AVAILABLE:
            raise unittest.SkipTest("HamDRM absent")

    def _filtre(self, y):
        import audio
        ds, flt, cuts = audio.Downsampler(), qrmfilter.DrmQrmFilter(), 0
        for i in range(0, len(y), 4800):
            flt.process(ds.process(y[i:i + 4800]))
            cuts = max(cuts, flt.cut)
        return cuts

    def test_signal_propre_intact(self):
        for mode in (0, 1, 2):
            self.assertEqual(self._filtre(_signal(snr=30, mode=mode, qam=2)), 0, mode)

    def test_porteuse_effacee_pilote_garde(self):
        y8 = np.zeros(8000 * 3)
        t = np.arange(len(y8)) / 8000
        y8 += 2000 * np.random.default_rng(2).standard_normal(len(y8))
        y8 += 20000 * np.sin(2 * np.pi * 1203 * t) + 20000 * np.sin(2 * np.pi * 1475 * t)
        z, n = qrmfilter.clean_drm(y8)
        Z = np.abs(np.fft.rfft(z[8000:16000]))
        f = np.fft.rfftfreq(8000, 1 / 8000)
        self.assertGreater(n, 0)
        self.assertLess(Z[np.argmin(abs(f - 1203))], Z[np.argmin(abs(f - 1475))] / 30)   # brouilleur effacé
        X = np.abs(np.fft.rfft(y8[8000:16000]))
        self.assertGreater(Z[np.argmin(abs(f - 1475))], 0.8 * X[np.argmin(abs(f - 1475))])  # pilote gardé

    def test_deux_porteuses_image_recue(self):
        # deux porteuses aussi fortes que le signal : avant 0 segment, avec le coupe-porteuse l'image entière
        import engine
        got = []
        eng = engine.RxEngine("F4GOP", tempfile.mkdtemp(), on_image=lambda *a: got.append(a))
        import audio
        y = _signal(qrm_hz=(1203, 2300), qrm_db=0.0)
        ds = audio.Downsampler()
        for i in range(0, len(y), 4800):
            x48 = y[i:i + 4800]
            eng.process_drm(x48, ds.process(x48))
        self.assertGreaterEqual(eng.drm_files, 1, eng.drm_status)


if __name__ == "__main__":
    unittest.main()
