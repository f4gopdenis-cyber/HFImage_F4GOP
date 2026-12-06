"""2.66 (Keith Woodley) : liste des stations (ma fréquence, tri par fréquence, favoris) ; choisir une image
en vignettes."""
import gc
import json
import os
import sys
import tempfile
import time
import tkinter as tk
import unittest
from types import SimpleNamespace
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))


class Liste(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        try:
            import app
        except (ImportError, OSError) as e:
            raise unittest.SkipTest(str(e))
        cls.app_mod = app
        conf = os.path.join(tempfile.mkdtemp(), "c.json")
        with open(conf, "w") as f:
            json.dump({"callsign": "VK6WK", "licence_ok": "1.0", "lang": "en", "net_on": False}, f)
        cls.conf = conf
        gc.collect()
        cls.p = mock.patch.object(app, "CONF_PATH", conf)
        cls.p.start()
        try:
            cls.a = app.App()
        except Exception as e:
            cls.p.stop()
            raise unittest.SkipTest(str(e))

    @classmethod
    def tearDownClass(cls):
        cls.a.destroy()
        cls.p.stop()
        import i18n
        i18n.set_lang("fr")

    def test_filtre_tri_favoris(self):
        a = self.a
        now = time.time()
        a.online = {k: {"call": k, "freq": f, "seen": now} for k, f in
                    (("VK6NJP", 7127000), ("F4GOP", 7058000), ("VK6ATI", 7128500), ("G4PEN", 14230000))}
        a.rig_freq = 7127000
        a.v_heard_sort.set("freq")
        a.v_heard_show.set("all")
        a._heard_refresh()
        self.assertEqual(a._heard_names, ["F4GOP", "VK6NJP", "VK6ATI", "G4PEN"])
        a.v_heard_show.set("freq")
        a._heard_refresh()
        self.assertEqual(a._heard_names, ["VK6NJP", "VK6ATI"])
        a._heard_fav_toggle("G4PEN")
        self.assertEqual(a._heard_names[0], "G4PEN")                  # favori : en tête, toujours affiché
        self.assertTrue(a.lst_heard.get(0).rstrip().endswith("+"))
        self.assertEqual(json.load(open(self.conf))["heard_favs"], ["G4PEN"])
        a._heard_fav_toggle("G4PEN")
        self.assertNotIn("G4PEN", a._heard_names)
        a.v_heard_show.set("all")
        a.v_heard_sort.set("call")
        a._heard_refresh()
        self.assertEqual(a._heard_names, ["F4GOP", "G4PEN", "VK6ATI", "VK6NJP"])

    def test_vignettes(self):
        from PIL import Image
        import imgpicker
        d = tempfile.mkdtemp()
        for k, col in enumerate(("red", "green", "blue")):
            Image.new("RGB", (640, 480), col).save(os.path.join(d, f"i{k}.jpg"))
            os.utime(os.path.join(d, f"i{k}.jpg"), (time.time() + k, time.time() + k))
        open(os.path.join(d, "notes.txt"), "w").write("x")
        self.assertEqual([os.path.basename(p) for p in imgpicker.list_images(d)], ["i2.jpg", "i1.jpg", "i0.jpg"])
        a = self.a
        a.conf["last_img_dir"] = d
        with mock.patch.object(a, "load_image") as li:
            a.pick_image()
            w = a._picker
            w.win.geometry("700x400")
            t0 = time.time()
            while time.time() - t0 < 1.0:
                a.update()
                time.sleep(0.02)
            self.assertEqual(len(w.paths), 3)
            self.assertEqual(len(w.cv.find_withtag("all")) >= 6, True)
            x, y = w._xy(1)
            w._dbl(SimpleNamespace(x=x + 10, y=y + 10))
            li.assert_called_once_with(os.path.join(d, "i1.jpg"))
        self.assertFalse(w.alive())


if __name__ == "__main__":
    unittest.main()
