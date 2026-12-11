"""2.81 (comme TxPix 0.48.22) : barre RX en 4 couleurs (bleu / vert / orange / rouge), clic = conseil."""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))


class Zones(unittest.TestCase):
    def test_seuils(self):
        try:
            from panel import StatusPanel as S
        except (ImportError, OSError) as e:
            self.skipTest(str(e))
        self.assertEqual(S.lvl_zone(-62), "low")
        self.assertEqual(S.lvl_zone(-45), "ok")
        self.assertEqual(S.lvl_zone(-33), "ok")
        self.assertEqual(S.lvl_zone(-20), "ok")
        self.assertEqual(S.lvl_zone(-14), "warn")
        self.assertEqual(S.lvl_zone(-10), "clip")
        self.assertEqual(S.lvl_zone(-4), "clip")

    def test_barre(self):
        try:
            import tkinter as tk
            from panel import StatusPanel
            root = tk.Tk()
        except Exception as e:
            self.skipTest(str(e))
        try:
            p = StatusPanel(root)
            c, val, _ = p.bars["RX"]
            for db, zone in ((-62, "low"), (-33, "ok"), (-14, "warn"), (-4, "clip")):
                p.set_bar("RX", db, -60, 0, f"{db} dBFS")
                fill = c.itemcget(c.find_withtag("b")[0], "fill")
                self.assertEqual(fill, p.LVL_COLORS[False][zone])
                if zone == "ok":
                    self.assertEqual(val.cget("fg"), p.bars["SNR"][1].cget("fg"))
                else:
                    self.assertEqual(val.cget("fg"), p.LVL_COLORS[False][zone])
        finally:
            root.destroy()
