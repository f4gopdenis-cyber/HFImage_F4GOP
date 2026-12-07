"""2.68 (M0GRY) : mode réduit, comme TxPix (fenêtre d'environ 683 x 728 pour tenir à côté de TxPix)."""
import gc
import json
import os
import sys
import tempfile
import time
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))


def _wait(a, s):
    t0 = time.time()
    while time.time() - t0 < s:
        a.update()
        time.sleep(0.02)


class ModeReduit(unittest.TestCase):
    def test_aller_retour_et_reouverture(self):
        try:
            import app
        except (ImportError, OSError) as e:
            raise unittest.SkipTest(str(e))
        from PIL import Image
        conf = os.path.join(tempfile.mkdtemp(), "c.json")
        with open(conf, "w") as f:
            json.dump({"callsign": "M0GRY", "licence_ok": app.App.LICENCE_VERSION, "lang": "en",
                       "net_on": False, "win_geom": "1200x850+10+10"}, f)
        gc.collect()
        with mock.patch.object(app, "CONF_PATH", conf):
            try:
                a = app.App()
            except Exception as e:
                raise unittest.SkipTest(str(e))
            try:
                _wait(a, 1.8)

                def pos():
                    return {k: p.sash_coord(0) for k, p in a.panes.items() if len(p.panes()) >= 2}
                avant = pos()
                a.set_compact(True)
                _wait(a, 0.8)
                a.set_compact(False)
                _wait(a, 1.2)
                self.assertEqual(pos(), avant)                         # 2.71 : disposition complète intacte
                a.lb_rx.set_image(Image.new("RGB", (320, 240), "red"))
                a.set_compact(True)
                _wait(a, 0.5)
                self.assertNotIn(str(a._right), [str(x) for x in a._main_pane.panes()])
                self.assertIn(str(a.cmp), [str(x) for x in a._main_pane.panes()])
                self.assertLessEqual(a.winfo_width(), 700)
                self.assertIsNotNone(a.cmp_pic.pil)                     # image RX recopiée
                a.show_tab("tx")
                self.assertEqual(a._cmp_side, "TX")
                a.lb_cmp.set_image(Image.new("RGB", (200, 100), "blue"))
                self.assertEqual(a.cmp_pic.pil.size, (200, 100))         # image TX recopiée
                a._show_message("VK6NJP", "hello")
                self.assertIn("hello", a.cmp_msg.cget("text"))
                a._show_translation(1, "hello", "fr", ("bonjour", "en"))     # 2.70 : traduction aussi
                self.assertIn("bonjour", a.cmp_msg.cget("text"))
                with mock.patch.object(a, "paste_image") as pi:             # 2.70 : Ctrl+V colle l'image TX
                    a._cmp_side_set("RX")
                    from types import SimpleNamespace
                    self.assertEqual(a._ctrl_v(SimpleNamespace(widget=a.cmp_pic)), "break")
                    pi.assert_called_once()
                    self.assertEqual(a._cmp_side, "TX")
                a.geometry("690x740+50+60")
                _wait(a, 0.3)
                a.set_compact(False)
                _wait(a, 0.5)
                self.assertIn(str(a._right), [str(x) for x in a._main_pane.panes()])
                c = json.load(open(conf))
                self.assertFalse(c["compact"])
                wc = int(c["win_geom_cmp"].split("x")[0])          # Windows peut ajuster de quelques pixels
                self.assertLess(wc, 800)
                self.assertGreater(int(c["win_geom"].split("x")[0]), 1000)   # taille du mode complet gardée
                a.set_compact(True)
                _wait(a, 0.3)
            finally:
                a.destroy()
            self.assertTrue(json.load(open(conf))["compact"])
            gc.collect()
            b = app.App()                                               # rouvert en mode réduit
            try:
                _wait(b, 1.0)
                self.assertTrue(b.conf.get("compact"))
                self.assertIsNotNone(b.cmp)
            finally:
                b.destroy()


if __name__ == "__main__":
    unittest.main()
