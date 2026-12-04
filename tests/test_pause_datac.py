"""2.63 : démodulateurs HFImage en pause pendant un signal EasyPal (le décodeur EasyPal n'est jamais retardé)."""
import os
import sys
import time
import unittest
from types import SimpleNamespace

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))


class PauseDatac(unittest.TestCase):
    def test_regle(self):
        try:
            import app
        except (ImportError, OSError) as e:
            raise unittest.SkipTest(str(e))
        a = SimpleNamespace(DRM_HOLD_S=app.App.DRM_HOLD_S, rx_engine=SimpleNamespace(drm_t=0.0))
        f = app.App._datac_paused
        now = time.time()
        self.assertFalse(f(a, now))                                # pas de signal EasyPal
        a.rx_engine.drm_t = now - 0.5
        self.assertTrue(f(a, now))                                 # signal EasyPal en cours
        a.rx_engine.drm_t = now - 2.0
        self.assertFalse(f(a, now))                                # fini depuis 2 s : on reprend
        a.rx_engine = SimpleNamespace()
        self.assertFalse(f(a, now))                                # moteur sans HamDRM


if __name__ == "__main__":
    unittest.main()
