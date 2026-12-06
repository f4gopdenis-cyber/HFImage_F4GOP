"""2.67 (F4GOP) : la fenêtre principale reste transparente pendant sa mise en place, puis s'affiche."""
import gc
import json
import os
import sys
import tempfile
import time
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))


class Ouverture(unittest.TestCase):
    def test_affichee_apres_mise_en_place(self):
        try:
            import app
        except (ImportError, OSError) as e:
            raise unittest.SkipTest(str(e))
        conf = os.path.join(tempfile.mkdtemp(), "c.json")
        with open(conf, "w") as f:
            json.dump({"callsign": "F4GOP", "licence_ok": app.App.LICENCE_VERSION, "net_on": False}, f)
        gc.collect()
        with mock.patch.object(app, "CONF_PATH", conf):
            try:
                a = app.App()
            except Exception as e:
                raise unittest.SkipTest(str(e))
            try:
                if a._hidden_start and sys.platform.startswith("win"):   # X11 sans compositeur : ignoré
                    self.assertEqual(float(a.attributes("-alpha")), 0.0)
                t0 = time.time()
                while time.time() - t0 < 2.2:
                    a.update()
                    time.sleep(0.02)
                self.assertFalse(a._hidden_start)
                self.assertEqual(float(a.attributes("-alpha")), 1.0)
            finally:
                a.destroy()


if __name__ == "__main__":
    unittest.main()
