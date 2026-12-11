"""2.77 (VK6NJP) : ID écrit dans la cascade (comme EasyPal / TxPix), en morse, ou les deux."""
import os
import sys
import unittest

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))


def _app():
    try:
        import app
        return app
    except (ImportError, OSError) as e:
        raise unittest.SkipTest(str(e))


def _band(x, lo, hi):
    X = np.abs(np.fft.rfft(x.astype(float)))
    f = np.fft.rfftfreq(len(x), 1 / 8000)
    return X[(f > lo) & (f < hi)].sum() / X.sum()


class IdCascade(unittest.TestCase):
    def test_morse_par_defaut(self):
        app = _app()
        a = app.App._id_audio({"call": "VK6NJP"})
        self.assertEqual(a.dtype, np.int16)
        self.assertGreater(_band(a, 1450, 1550), 0.5)          # porteuse morse 1500 Hz

    def test_cascade(self):
        app = _app()
        a = app.App._id_audio({"call": "VK6NJP", "id_mode": "wf", "volume": 5})
        self.assertGreater(len(a) / 8000, 2.0)
        self.assertLess(_band(a, 1450, 1550), 0.2)               # étalé sur 400-2600 Hz
        self.assertGreater(_band(a, 300, 2700), 0.95)

    def test_cascade_et_morse(self):
        app = _app()
        wf = app.App._id_audio({"call": "VK6NJP", "id_mode": "wf"})
        cw = app.App._id_audio({"call": "VK6NJP", "id_mode": "cw"})
        both = app.App._id_audio({"call": "VK6NJP", "id_mode": "both"})
        self.assertEqual(len(both), len(wf) + len(cw))

    def test_description(self):
        app = _app()
        fake = type("F", (), {"_id_audio": staticmethod(app.App._id_audio)})()
        _, dur, _, what = app.App._job_audio(fake, {"kind": "cw", "call": "VK6NJP", "id_mode": "wf"})
        self.assertEqual(what, "identification cascade")
        self.assertGreater(dur, 2.0)
