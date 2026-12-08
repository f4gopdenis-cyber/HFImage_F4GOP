"""2.73 (F4EEH) : vignettes de « Sites des stations » à la taille de la fenêtre, toutes visibles ;
taille et place de la fenêtre retenues même si on quitte HFImage en la laissant ouverte."""
import gc
import json
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import sites  # noqa: E402


class Layout(unittest.TestCase):
    def check_fits(self, n, W, H, foot=40):
        cols, tw, th = sites.layout(n, W, H, foot)
        rows = (n + cols - 1) // cols
        self.assertEqual(th, tw * 3 // 4)
        if tw > sites.MIN_TW:
            self.assertLessEqual(8 + cols * (tw + 16), W)
            self.assertLessEqual(8 + rows * (th + foot + 16), H)
        return cols, tw

    def test_grandit_et_retrecit(self):
        small = self.check_fits(6, 700, 450)[1]
        big = self.check_fits(6, 1400, 900)[1]
        self.assertGreater(big, small)
        self.assertGreater(small, sites.MIN_TW)        # 6 stations tiennent dans 700 x 450

    def test_bornes(self):
        self.assertEqual(self.check_fits(1, 3000, 3000)[1], sites.MAX_TW)
        cols, tw = self.check_fits(40, 500, 300)
        self.assertEqual(tw, sites.MIN_TW)            # trop de stations : taille mini + défilement
        self.assertGreaterEqual(cols, 1)

    def test_vignette_nette(self):
        from PIL import Image
        c = {"raw": Image.new("RGB", (1600, 1200)), "img": Image.new("RGB", (200, 150))}
        self.assertEqual(sites.SitesWindow._thumb(c, 400, 300).size, (400, 300))
        self.assertEqual(sites.SitesWindow._thumb(c, 120, 90).size, (120, 90))


class Fenetre(unittest.TestCase):
    def setUp(self):
        gc.collect()
        try:
            import app
        except (ImportError, OSError) as e:
            raise unittest.SkipTest(str(e))
        self.app = app
        d = tempfile.mkdtemp()
        self.conf = os.path.join(d, "c.json")
        with open(self.conf, "w") as f:
            json.dump({"callsign": "F4EEH", "licence_ok": "1.0", "lang": "fr", "net_on": False}, f)
        self.p = mock.patch.object(app, "CONF_PATH", self.conf)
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

    def test_retenue_en_quittant(self):
        a = self.a
        a.show_sites()
        w = a.sites_win
        w.geometry("700x500+30+40")
        a.update()
        a._keep_open_geoms()
        self.assertTrue(a.conf["sites_geom"].startswith("700x500"))
