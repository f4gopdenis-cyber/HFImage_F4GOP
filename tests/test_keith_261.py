"""2.61 (Keith Woodley) : liens cliquables et texte copiable dans les messages, « Chercher » de la carte,
vignettes des sites lisibles avec de grandes polices."""
import os
import sys
import time
import tkinter as tk
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))


class Tk(unittest.TestCase):
    def setUp(self):
        try:
            self.root = tk.Tk()
        except tk.TclError as e:
            raise unittest.SkipTest(str(e))

    def tearDown(self):
        self.root.destroy()

    def test_message_avec_lien(self):
        import app
        url = "https://github.com/f4gopdenis-cyber/HFImage_F4GOP/releases/tag/v2.61"
        seen = {}

        def poke():
            top = [w for w in self.root.winfo_children() if isinstance(w, tk.Toplevel)][-1]
            txt = next(w for f in top.winfo_children() for w in f.winfo_children() if isinstance(w, tk.Text))
            seen["text"] = txt.get("1.0", "end-1c")
            seen["url"] = txt.get(*txt.tag_ranges("url")[:2])
            with mock.patch("webbrowser.open") as wb:
                i = txt.index(txt.tag_ranges("url")[0])
                bb = txt.bbox(i)
                txt.event_generate("<Enter>", x=bb[0] + 2, y=bb[1] + 2)
                txt.event_generate("<Motion>", x=bb[0] + 2, y=bb[1] + 2)
                txt.event_generate("<Button-1>", x=bb[0] + 2, y=bb[1] + 2)
                seen["opened"] = wb.call_args
            btn = [w for f in top.winfo_children() for w in f.winfo_children() if isinstance(w, tk.Button)]
            next(b for b in btn if b.cget("text") == "Oui").invoke()
        self.root.after(300, poke)
        v = app._link_box(self.root, "HFImage", "Mettre à jour ?\n\nNouveautés : " + url + "\n", "askyesno")
        self.assertTrue(v)
        self.assertIn(url, seen["text"])
        self.assertEqual(seen["url"], url)
        self.assertEqual(seen["opened"][0][0], url)

    def test_vignettes_textes_coupes(self):
        import tkinter.font as tkfont
        import sites
        f = tkfont.Font(family="TkDefaultFont", size=20)
        t = sites._fit("SWL6ERIC Eric — a very long name indeed", f, 190)
        self.assertTrue(t.endswith("…"))
        self.assertLessEqual(f.measure(t), 190)
        m = sites._fit_lines("[Errno 2] Name or service not known (www.crac.50webs.com) " * 3, f, 190, 140)
        self.assertLessEqual(len(m.splitlines()), 140 // f.metrics("linespace"))
        self.assertTrue(all(f.measure(x) <= 190 for x in m.splitlines()))

    def test_chercher_garde_le_zoom(self):
        import stationmap
        prov = lambda: ({"call": "VK6WK", "pos": (-32.0, 115.9)},
                        [{"call": "F4EEH", "pos": (48.8, -0.5), "ok": True}])
        m = stationmap.MapWindow(self.root, prov, tr=lambda s: s)
        try:
            t0 = time.time()
            while time.time() - t0 < 0.5:
                self.root.update()
                time.sleep(0.05)
            W, H = m._size()
            m.view = stationmap.View(10, 45, 20, W, H)       # zoom choisi : 20°
            self.assertTrue(m.find("F4EEH"))
            self.assertAlmostEqual(m.view.w / m.view.ppd, 20, places=3)
            self.assertAlmostEqual(m.view.lon, -0.5)
            self.assertTrue(m.cv.find_withtag("pulse"))
            self.assertIn("km", m.info.cget("text"))
            m.view = stationmap.View(0, 0, 360, W, H)         # monde entier : zoom régional
            m.find("F4EEH")
            self.assertAlmostEqual(m.view.w / m.view.ppd, 25, places=3)
        finally:
            m.close()


class EmissionTraduite(unittest.TestCase):
    def test_source(self):
        s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "app.py"),
                 encoding="utf-8").read()
        self.assertIn('tr("Le détail est dans le journal (Réglages → Ouvrir le journal).")', s)


if __name__ == "__main__":
    unittest.main()
