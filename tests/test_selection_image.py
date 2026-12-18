"""2.86 (demande de Bill G4OAX) : outil de sélection sur une image (copier / enregistrer / émettre
la partie choisie)."""
import gc
import json
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from PIL import Image  # noqa: E402

try:
    import selcrop  # noqa: E402
except ImportError as e:                      # pas de Tk / ImageTk
    selcrop = None
    _why = str(e)


@unittest.skipIf(selcrop is None, "tkinter absent")
class Geometrie(unittest.TestCase):
    def test_trace_dans_tous_les_sens(self):
        self.assertEqual(selcrop.drag_rect(50, 40, 10, 5, None, 100, 80), (10, 5, 50, 40))
        self.assertEqual(selcrop.drag_rect(10, 10, 500, -50, None, 100, 80), (10, 0, 100, 10))   # bornée

    def test_proportions(self):
        r = selcrop.drag_rect(0, 0, 40, 10, (4, 3), 200, 200)
        self.assertAlmostEqual((r[2] - r[0]) / (r[3] - r[1]), 4 / 3)
        r = selcrop.drag_rect(90, 10, 0, 100, (1, 1), 100, 100)      # vers le bas à gauche, limité
        self.assertAlmostEqual(r[2] - r[0], r[3] - r[1])
        self.assertTrue(r[0] >= 0 and r[3] <= 100)

    def test_deplacement_arrete_au_bord(self):
        self.assertEqual(selcrop.move_rect((10, 10, 30, 30), 500, -500, 100, 100), (80, 0, 100, 20))

    def test_poignees(self):
        r = selcrop.resize_rect((10, 10, 50, 50), "se", 70, 90, None, 100, 100)
        self.assertEqual(r, (10, 10, 70, 90))
        r = selcrop.resize_rect((10, 10, 50, 50), "w", 60, 0, None, 100, 100)   # ne se retourne pas
        self.assertEqual(r[2] - r[0], selcrop.MIN)
        r = selcrop.resize_rect((10, 10, 50, 40), "e", 90, 0, (16, 9), 100, 100)
        self.assertAlmostEqual((r[2] - r[0]) / (r[3] - r[1]), 16 / 9, places=3)

    def test_mise_aux_proportions(self):
        r = selcrop.fit_ratio((0, 0, 100, 100), (16, 9), 100, 100)
        self.assertAlmostEqual((r[2] - r[0]) / (r[3] - r[1]), 16 / 9, places=3)
        self.assertTrue(0 <= r[0] and r[2] <= 100 and 0 <= r[1] and r[3] <= 100)

    def test_decoupe(self):
        im = Image.new("RGB", (40, 30), "red")
        im.paste((0, 0, 255), (10, 5, 20, 15))
        out = selcrop.crop(im, (20.4, 15.2, 9.6, 4.8))
        self.assertEqual(out.size, (10, 10))
        self.assertEqual(out.getpixel((5, 5)), (0, 0, 255))

    def test_effacer(self):                                       # 2.92 (G4OAX)
        im = Image.new("RGB", (40, 30), "red")
        out = selcrop.erase(im, (10, 5, 20, 15))
        self.assertEqual(out.getpixel((15, 10)), (255, 255, 255))
        self.assertEqual(out.getpixel((5, 5)), (255, 0, 0))
        self.assertEqual(im.getpixel((15, 10)), (255, 0, 0))          # l'original ne change pas
        out = selcrop.erase(Image.new("RGBA", (40, 30), "red"), (10, 5, 20, 15))
        self.assertEqual(out.getpixel((15, 10))[3], 0)                 # transparent


class DansLeProgramme(unittest.TestCase):
    def test_fenetre(self):
        gc.collect()
        try:
            import app
            import clip
            import tkinter as tk
        except (ImportError, OSError) as e:
            raise unittest.SkipTest(str(e))
        d = tempfile.mkdtemp()
        conf = os.path.join(d, "c.json")
        with open(conf, "w") as f:
            json.dump({"callsign": "G4OAX", "licence_ok": "1.0", "lang": "en", "net_on": False,
                       "folder": d}, f)
        with mock.patch.object(app, "CONF_PATH", conf):
            try:
                a = app.App()
            except Exception as e:
                raise unittest.SkipTest(str(e))
            try:
                a.v_folder.set(d)
                a.update()
                # entrée dans le menu du clic droit de l'image TX
                src = Image.new("RGB", (400, 300), "green")
                src.paste((255, 0, 0), (100, 100, 200, 150))
                a.src_img, a.src_path = src, os.path.join(d, "photo.png")
                labels = []
                with mock.patch.object(tk.Menu, "tk_popup", lambda self, x, y: labels.extend(
                        self.entrycget(i, "label") for i in range(self.index("end") + 1)
                        if self.type(i) == "command")):
                    a.lb_cmp.menu_cb(mock.Mock(x=5, y=5, x_root=5, y_root=5))
                    a._rx_menu(mock.Mock(x=5, y=5, x_root=5, y_root=5))
                self.assertEqual(sum("Select part of the picture" in l for l in labels), 2, labels)

                w = a.crop_tx_image()
                w.geometry("600x500")
                a.update()
                self.assertEqual(str(w.b_copy.cget("state")), "disabled")   # rien de choisi
                # tracé à la souris : coin (100, 100) -> (200, 150) de l'image
                s, ox, oy = w.scale, w.ox, w.oy
                pt = lambda x, y: mock.Mock(x=int(round(ox + x * s)), y=int(round(oy + y * s)))  # noqa: E731
                w.press(pt(100, 100))
                w.motion(pt(200, 150))
                w.release(pt(200, 150))
                sel = w.selection()
                self.assertLessEqual(abs(sel.width - 100), 2)
                self.assertLessEqual(abs(sel.height - 50), 2)
                self.assertIn("Selection:", w.lb_size.cget("text"))
                # déplacement par l'intérieur, sans sortir de l'image
                w.press(pt(150, 125))
                w.motion(pt(1000, 125))
                w.release(pt(1000, 125))
                self.assertEqual(round(w.rect[2]), 400)
                w.select_all()
                self.assertEqual(w.selection().size, (400, 300))
                w.press(pt(10, 10))                       # clic dans la sélection : la déplace
                self.assertEqual(w.drag[0], "move")
                w.release(pt(10, 10))
                w.rect = None
                w.press(pt(100, 100)); w.motion(pt(200, 150)); w.release(pt(200, 150))  # noqa: E702

                got = []
                with mock.patch.object(clip, "copy_image", lambda im: got.append(im.size)):
                    w.copy()
                self.assertEqual(got, [w.selection().size])

                # 2.92 (G4OAX) : supprimer la partie choisie, puis défaire / refaire
                self.assertEqual(str(w.b_del.cget("text")), "Delete the selection")
                self.assertEqual(str(w.b_undo.cget("state")), "disabled")
                cx, cy = [int((w.rect[i] + w.rect[i + 2]) / 2) for i in (0, 1)]
                kept = w.rect
                w.delete()
                self.assertIsNone(w.rect)
                self.assertEqual(w.img.getpixel((cx, cy)), (255, 255, 255))
                self.assertEqual(str(w.b_del.cget("state")), "disabled")
                self.assertEqual(str(w.b_copy.cget("state")), "normal")     # toute l'image modifiée
                self.assertEqual(w.selection().size, (400, 300))
                self.assertIn("whole edited picture", w.lb_size.cget("text"))
                w.undo()
                self.assertEqual(w.img.getpixel((cx, cy)), (255, 0, 0))
                self.assertEqual(str(w.b_copy.cget("state")), "disabled")
                w.rect = kept
                w.draw()

                size = w.selection().size
                w.to_tx()
                a.update()
                self.assertFalse(w.winfo_exists())
                self.assertEqual(a.src_img.size, size)
                self.assertIn(os.path.join(d, "sélections"), a.src_path)
                self.assertEqual(a.src_img.convert("RGB").getpixel((size[0] // 2, size[1] // 2)), (255, 0, 0))

                # image reçue (fichier) : la fenêtre s'ouvre aussi
                p = os.path.join(d, "rx.png")
                Image.new("RGB", (64, 48), "blue").save(p)
                w2 = a.crop_dialog(p)
                a.update()
                self.assertEqual(w2.img.size, (64, 48))
                w2.destroy()
            finally:
                a._closing = True
                a.destroy()
                import i18n
                i18n.set_lang("fr")
