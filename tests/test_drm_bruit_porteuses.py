"""2.64 : décodeur EasyPal, bruit mesuré porteuse par porteuse : un brouilleur sur une partie de la bande ne
fait plus perdre la moitié des trames (porteuse à -10 dB : avant 25 segments sur 52, maintenant l'image complète)."""
import os
import sys
import unittest

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))


class BruitParPorteuse(unittest.TestCase):
    def test_brouilleur(self):
        import hamdrm
        if not hamdrm.AVAILABLE:
            raise unittest.SkipTest("HamDRM absent")
        rng = np.random.default_rng(1)
        p = hamdrm.make_params("F4GOP", mode=1, bandwidth=1, qam=1, protection=0)
        x = hamdrm.tx_file(rng.integers(0, 256, 6000, dtype=np.uint8).tobytes(), "essai", "jpg", p).astype(float)
        fs = 48000
        x = np.concatenate([np.zeros(fs), x, np.zeros(fs)])
        t = np.arange(len(x)) / fs
        sp = np.mean(x[fs:-fs] ** 2)
        n = rng.standard_normal(len(x))
        F = np.fft.rfft(n)
        f = np.fft.rfftfreq(len(n), 1 / fs)
        F[(f < 300) | (f > 2800)] *= 0.3
        n = np.fft.irfft(F, len(n))
        n *= np.sqrt(sp / 10 ** 1.2 / np.mean(n ** 2))                 # S/B 12 dB
        y = x + n + np.sqrt(2 * sp * 10 ** -1.0) * np.sin(2 * np.pi * 1503 * t)   # porteuse à -10 dB
        y = (y / (np.max(np.abs(y)) * 1.2)).astype(np.float32)
        rx = hamdrm.Receiver()
        rx.reset()
        for i in range(0, len(y), 4800):
            rx.process(y[i:i + 4800])
        st = rx.status()
        # avant la 2.64 : 25 segments sur 52, pas d'image ; maintenant : image complète
        self.assertEqual(len(rx.files()) + (1 if st["seg_received"] >= st["seg_total"] > 0 else 0) > 0, True, st)


if __name__ == "__main__":
    unittest.main()
