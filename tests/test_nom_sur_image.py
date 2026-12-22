"""2.99 (VK6ATI) : nom du fichier sélectionnable sous l'image TX, copié puis collé sur l'image."""
import gc
import json
import os
import sys
import tempfile
import tkinter as tk
import unittest
from types import SimpleNamespace
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from PIL import Image  # noqa: E402

NOM = "Australian Reptile - Frilled lizard"


class NomSurImage(unittest.TestCase):
    def setUp(self):
        try:
            import app
            from PIL import ImageGrab
        except (ImportError, OSError) as e:
            raise unittest.SkipTest(str(e))
        gc.collect()
        d = tempfile.mkdtemp()
        conf = os.path.join(d, "c.json")
        with open(conf, "w") as f:
            json.dump({"callsign": "VK6ATI", "licence_ok": "1.0", "lang": "en", "net_on": False}, f)
        for target, name, val in ((app, "CONF_PATH", conf), (ImageGrab, "grabclipboard", lambda: None)):
            p = mock.patch.object(target, name, val)
            p.start()
            self.addCleanup(p.stop)
        try:
            self.a = app.App()
        except Exception as e:
            raise unittest.SkipTest(str(e))
        self.addCleanup(self._close)
        self.photo = os.path.join(d, NOM + ".jpg")
        Image.new("RGB", (442, 800), (160, 90, 60)).save(self.photo)
        self.a.geometry("1400x900+0+0")
        self.a.show_tab("tx")
        self.a.load_image(self.photo)
        self.a.update()

    def _close(self):
        self.a.tx_editor.cancel()
        self.a.destroy()
        self.a = None
        gc.collect()

    def menu(self, fn, widget):
        out = {}

        def popup(m, x, y):
            for i in range(m.index("end") + 1):
                if m.type(i) == "command":
                    out[m.entrycget(i, "label")] = (m.entrycget(i, "state"), lambda i=i: m.invoke(i))
        with mock.patch.object(tk.Menu, "tk_popup", popup):
            fn(SimpleNamespace(widget=widget, x=5, y=5, x_root=5, y_root=5))
        return out

    def test_selection_copier_coller(self):
        a, w = self.a, self.a.lb_src_info
        self.assertTrue(w.cget("text").startswith(NOM + ".jpg — JPEG — 442×800"))
        w.focus_force()
        w.select_range(0, len("Australian Reptile"))
        a.update()
        a.clipboard_clear()
        w.event_generate("<<Copy>>")
        a.update()
        self.assertEqual(a.clipboard_get(), "Australian Reptile")
        self.assertEqual(a._ctrl_v(SimpleNamespace(widget=w)), "break")       # le curseur est encore dans la ligne
        self.assertEqual([b["text"] for b in a.bubbles], ["Australian Reptile"])
        self.assertEqual(a.tx_editor.sel, ("b", 0))
        im = a._tx_source()                                     # le texte est bien dessiné sur l'image à émettre
        self.assertNotEqual(im.convert("RGB").tobytes(), a.src_img.convert("RGB").tobytes())

    def test_menus(self):
        a, w = self.a, self.a.lb_src_info
        m = self.menu(a._src_info_menu, w)
        self.assertEqual(m["Put the selection on the picture"][0], "disabled")
        m["Copy the file name"][1]()
        self.assertEqual(a.clipboard_get(), NOM)
        m["Put the file name on the picture"][1]()
        w.select_all()
        self.menu(a._src_info_menu, w)["Put the selection on the picture"][1]()
        m = self.menu(a.tx_editor.menu, a.lb_cmp)
        m["Put the file name on the picture"][1]()
        m["Paste text (Ctrl+V)"][1]()
        self.assertEqual([b["text"] for b in a.bubbles], [NOM, w.cget("text"), NOM, NOM])

    def test_sans_fichier_ou_en_emission(self):
        a = self.a
        a.tx_busy = True
        self.assertFalse(a.paste_text("x"))
        a.tx_busy = False
        a._map_to_tx(Image.new("RGB", (300, 200)))              # carte des stations : pas de nom de fichier
        self.assertEqual(a.src_title(), "")
        a.clear_tx_image()
        self.assertFalse(a.paste_text("x"))
        self.assertEqual(a.bubbles, [])

    def test_ambiances_et_langue(self):
        a, w = self.a, self.a.lb_src_info
        for modern in (None, "Vert EasyPal", "Nuit"):
            a.look.set(theme="Nuit", modern=modern)
            a.look.apply(a)
            bg = a.lb_cmp_info.cget("background")
            self.assertEqual((w.cget("background"), w.cget("readonlybackground")), (bg, bg), modern)
            self.assertEqual(w.cget("foreground"), a.lb_cmp_info.cget("foreground"), modern)
        a.set_language("de")
        self.assertTrue(w.cget("text").startswith(NOM))


if __name__ == "__main__":
    unittest.main()
