"""3.01 (signalé par F4GOP) : changer « Durée max » ou « Largeur » recalcule l'image TX aussitôt, sans
devoir cliquer sur l'image (perte du focus)."""
import gc
import json
import os
import sys
import tempfile
import time
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))


class Aussitot(unittest.TestCase):
    def setUp(self):
        gc.collect()
        try:
            import app
        except (ImportError, OSError) as e:
            raise unittest.SkipTest(str(e))
        conf = os.path.join(tempfile.mkdtemp(), "c.json")
        with open(conf, "w") as f:
            json.dump({"callsign": "F4GOP", "licence_ok": "1.0", "lang": "fr", "net_on": False,
                       "seconds": 60}, f)
        self.p = mock.patch.object(app, "CONF_PATH", conf)
        self.p.start()
        try:
            self.a = app.App()
        except Exception as e:
            self.p.stop()
            raise unittest.SkipTest(str(e))
        self.a.show_tab("tx")
        self.a.update()
        self.a.v_sec.set(60)
        self.calls = []
        self.a.prepare = lambda sync=False: self.calls.append((self.a.v_sec.get(), self.a.v_width.get()))
        self.sec = self.trouve("TSpinbox", self.a.v_sec)
        self.width = self.trouve("TCombobox", self.a.v_width)

    def tearDown(self):
        self.a._closing = True
        self.a.destroy()
        self.a = None
        gc.collect()
        self.p.stop()

    def trouve(self, cls, var):
        todo = [self.a.tab_tx]
        while todo:
            w = todo.pop()
            if w.winfo_class() == cls and str(w.cget("textvariable")) == str(var):
                return w
            todo += w.winfo_children()
        self.fail(cls)

    def attend(self, s):
        fin = time.time() + s
        while time.time() < fin:
            self.a.update()
            time.sleep(0.01)

    def test_fleches_un_seul_calcul(self):
        for _ in range(3):
            self.sec.event_generate("<<Increment>>")
        self.attend(0.6)
        self.assertEqual(self.calls, [(150, "auto")])

    def test_largeur_tapee(self):
        self.width.focus_force()                           # les touches vont au champ qui a le focus
        self.a.update()
        self.a.v_width.set("6")                            # en cours de frappe : on attend la suite
        self.width.event_generate("<KeyRelease>", keysym="6")
        self.attend(1.0)
        self.assertEqual(self.calls, [])
        self.a.v_width.set("640")
        self.width.event_generate("<KeyRelease>", keysym="0")
        self.attend(1.0)
        self.assertEqual(self.calls, [(60, "640")])

    def test_duree_vide_sans_calcul(self):
        self.sec.focus_force()
        self.a.update()
        self.sec.delete(0, "end")
        self.sec.event_generate("<KeyRelease>", keysym="BackSpace")
        self.attend(1.0)
        self.assertEqual(self.calls, [])


if __name__ == "__main__":
    unittest.main()
