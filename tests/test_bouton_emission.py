"""2.83 (F4GOP, comme TxPix 0.49.5) : ÉMISSION de la couleur des autres boutons au repos ; orange pendant
la préparation / le dépôt, violet si la fréquence est occupée, rouge quand le poste émet."""
import gc
import inspect
import json
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))


class Bouton(unittest.TestCase):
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
            json.dump({"callsign": "F4GOP", "licence_ok": "1.0", "lang": "fr", "net_on": False,
                       "look_style": "moderne"}, f)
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

    def test_couleurs(self):
        a = self.a
        b, other = a.gbtn["tx"], a.gbtn["id"]
        self.assertEqual(b.cget("bg"), other.cget("bg"))              # repos : comme les autres
        a.tx_busy = True
        for text, st in (("■ Dépôt 45 %", "upload"), ("■ EN ÉMISSION", "tx")):
            a._tx_phase(text, st)
            self.assertEqual(b.cget("text"), text)
            self.assertEqual(b.cget("bg"), a.TX_PHASE[st][0])
        a.tx_busy = False
        a._tx_phase("■ Occupée", "waitfree")
        self.assertEqual(b.cget("bg"), a.TX_PHASE["waitfree"][0])

    def test_rouge_au_ptt(self):
        src = inspect.getsource(self.app.App._tx_thread)
        self.assertLess(src.index('"■ EN ÉMISSION"'), src.index("ptt.tx()"))
