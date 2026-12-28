"""3.04 (F4EEH) : bouton Afficher / Masquer à côté du mot de passe FTP (Réglages et Site web)."""
import gc
import json
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))


class AfficherMotDePasse(unittest.TestCase):
    def setUp(self):
        gc.collect()
        try:
            import app
            import hybrid
        except (ImportError, OSError) as e:
            raise unittest.SkipTest(str(e))
        conf = os.path.join(tempfile.mkdtemp(), "c.json")
        with open(conf, "w") as f:
            json.dump({"callsign": "F4GOP", "licence_ok": "1.0", "lang": "fr", "net_on": False,
                       "hyb_pass": hybrid.protect("secret1"), "web_pass": hybrid.protect("secret2"),
                       "web_own": True}, f)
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
        self.a.set_language("fr")
        self.a.destroy()
        self.a = None
        gc.collect()
        self.p.stop()

    def paires(self, root):
        """(champ, bouton) de chaque mot de passe sous `root`."""
        out, todo = [], [root]
        while todo:
            w = todo.pop()
            kids = w.winfo_children()
            todo += kids
            if [k.winfo_class() for k in kids] == ["TEntry", "TButton"] and str(kids[0].cget("show")):
                out.append(tuple(kids))
        return out

    def test_reglages(self):
        (ent, btn), = self.paires(self.a)
        self.assertEqual((ent.get(), ent.cget("show"), btn.cget("text")), ("secret1", "•", "Afficher"))
        btn.invoke()
        self.assertEqual((ent.cget("show"), btn.cget("text")), ("", "Masquer"))
        self.a.set_language("en")
        self.assertEqual(btn.cget("text"), "Hide")
        btn.invoke()
        self.assertEqual((ent.cget("show"), btn.cget("text")), ("•", "Show"))

    def test_masque_en_quittant(self):
        (ent, btn), = self.paires(self.a)
        btn.invoke()
        ent.event_generate("<Unmap>")
        self.a.update()
        self.assertEqual((ent.cget("show"), btn.cget("text")), ("•", "Afficher"))

    def test_site_web(self):
        self.a.web_dialog()
        self.a.update()
        (ent, btn), = self.paires(self.a._web_win)
        self.assertEqual(ent.get(), "secret2")
        btn.invoke()
        self.assertEqual((ent.cget("show"), btn.cget("text")), ("", "Masquer"))


if __name__ == "__main__":
    unittest.main()
