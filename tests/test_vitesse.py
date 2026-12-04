"""2.62 : « Mesurer la vitesse… » (comme TxPix) : mesure de 20 s puis rapport à copier."""
import gc
import json
import os
import sys
import tempfile
import time
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))


class Vitesse(unittest.TestCase):
    def test_mesure_et_rapport(self):
        try:
            import app
        except (ImportError, OSError) as e:
            raise unittest.SkipTest(str(e))
        conf = os.path.join(tempfile.mkdtemp(), "c.json")
        with open(conf, "w") as f:
            json.dump({"callsign": "F4GOP", "licence_ok": "1.0", "lang": "fr", "net_on": False}, f)
        gc.collect()
        with mock.patch.object(app, "CONF_PATH", conf):
            try:
                a = app.App()
            except Exception as e:
                raise unittest.SkipTest(str(e))
            try:
                a.SPEED_S = 1.5
                a.speed_test()
                self.assertIsNotNone(a._speed)
                a.speed_test()                                   # pas deux mesures à la fois
                a.ui(a.log, "essai")
                a._rx_prof["chunks"] += 10
                a._rx_prof["codec2"] += 0.2
                t0 = time.time()
                while a._speed is not None and time.time() - t0 < 6:
                    a.update()
                    time.sleep(0.02)
                self.assertIsNone(a._speed)
                self.assertNotIn("_tick", a.__dict__)            # fonctions normales remises
                top = [w for w in a.winfo_children() if w.winfo_class() == "Toplevel"][-1]
                box = next(w for w in top.winfo_children() if w.winfo_class() == "Text")
                rep = box.get("1.0", "end")
                self.assertIn("HFImage F4GOP", rep)
                self.assertIn("Processeur utilisé par HFImage", rep)
                self.assertIn("Retard des clics", rep)
                self.assertIn("_tick", rep)
                self.assertIn("log", rep)                        # tâche passée par la file de l'interface
            finally:
                a.destroy()


if __name__ == "__main__":
    unittest.main()
