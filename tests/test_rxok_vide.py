"""2.82 (F4GOP) : Rx Ok repart de zéro à chaque émission, même quand la même image (même numéro)
est émise à nouveau en mode hybride après avoir reçu l'image d'un autre."""
import gc
import inspect
import json
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))


class RxOk(unittest.TestCase):
    def setUp(self):
        gc.collect()
        try:
            import app
        except (ImportError, OSError) as e:
            raise unittest.SkipTest(str(e))
        self.app = app
        d = tempfile.mkdtemp()
        conf = os.path.join(d, "c.json")
        with open(conf, "w") as f:
            json.dump({"callsign": "F4GOP", "licence_ok": "1.0", "lang": "fr", "net_on": False}, f)
        self.p = mock.patch.object(app, "CONF_PATH", conf)
        self.p.start()
        try:
            self.a = app.App()
        except Exception as e:
            self.p.stop()
            raise unittest.SkipTest(str(e))
        self.a.update()

    def tearDown(self):
        self.a._closing = True
        self.a.destroy()
        self.a = None
        gc.collect()
        self.p.stop()

    def test_meme_image_hybride(self):
        a = self.a
        mine, other = 0x1234, 0x5678
        a._rxok_show(mine)
        for c in ("G4LVD", "DL1GVR", "EI7BFB"):
            a._rxok_add(c, 3, mine)
        self.assertEqual(len(a.rxok), 3)
        a._rxok_show(other)                     # image d'un autre reçue entre-temps
        a._rxok_add("F4GOP", 5, other)
        a._rxok_reset(None)                     # Émettre (hybride : numéro connu plus tard)
        a._rxok_reset(mine)                     # annonce construite : même numéro qu'avant
        self.assertEqual(a.rxok_ctx, mine)
        self.assertEqual(a.rxok, {})            # avant 2.82 : les 3 anciennes confirmations revenaient
        a._rxok_add("F6CEE", 2, mine)
        self.assertEqual(list(a.rxok), ["F6CEE"])

    def test_chemins_hybrides(self):
        src = inspect.getsource(self.app.App._job_audio)
        self.assertNotIn("self.ui(self._rxok_show", src)
        self.assertEqual(src.count("self.ui(self._rxok_reset"), 2)
