"""2.87 (F4GOP) : ouvrir le programme LiveCam pour ceux qui l'ont installé."""
import gc
import json
import os
import stat
import sys
import tempfile
import unittest
from unittest import mock

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src")
sys.path.insert(0, SRC)
import i18n  # noqa: E402
import livecam  # noqa: E402

WIN = sys.platform.startswith("win")


def _prog(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write("#!/bin/sh\n")
    os.chmod(path, os.stat(path).st_mode | stat.S_IXUSR)
    return path


class Recherche(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.ext = ".exe" if WIN else ""

    def test_trouve_dans_program_files(self):
        _prog(os.path.join(self.d, "Autre", "autre" + self.ext))
        p = _prog(os.path.join(self.d, "LiveCam", "LiveCam" + self.ext))
        self.assertEqual(livecam.find(None, [self.d]), p)

    def test_seul_programme_du_dossier_livecam(self):
        p = _prog(os.path.join(self.d, "Live Cam 2", "bin", "lc" + self.ext))
        self.assertEqual(livecam.find(None, [self.d]), p)

    def test_absent(self):
        _prog(os.path.join(self.d, "Autre", "autre" + self.ext))
        self.assertIsNone(livecam.find(None, [self.d]))
        self.assertIsNone(livecam.find(None, [os.path.join(self.d, "rien")]))

    def test_chemin_garde(self):
        p = _prog(os.path.join(self.d, "x", "cam" + self.ext))
        self.assertEqual(livecam.find(p, []), p)
        self.assertIsNone(livecam.find(os.path.join(self.d, "efface.exe"), []))   # désinstallé : on cherche

    def test_lancement_dans_son_dossier(self):
        with mock.patch("subprocess.Popen") as po:
            livecam.launch(os.path.join(self.d, "LiveCam", "LiveCam.exe"))
        args, kw = po.call_args
        self.assertEqual(args[0], [os.path.join(self.d, "LiveCam", "LiveCam.exe")])
        self.assertEqual(kw["cwd"], os.path.join(self.d, "LiveCam"))


class Traductions(unittest.TestCase):
    def test_menus_traduits(self):
        for lang in ("en", "de", "es", "it", "ru", "zh"):
            i18n.set_lang(lang)
            for s in ("Ouvrir LiveCam", "Photo de LiveCam : {0}", "Emplacement de LiveCam…", "LiveCam lancé : {0}",
                      "LiveCam n'a pas été trouvé sur cet ordinateur.", "Indiquer où il est installé ?"):
                self.assertNotEqual(i18n.tr(s), s, (lang, s))
        i18n.set_lang("fr")


class Menus(unittest.TestCase):
    def test_entrees(self):
        with open(os.path.join(SRC, "app.py"), encoding="utf-8") as f:
            app = f.read()
        self.assertIn('VERSION = "2.87"', app)
        self.assertIn("command=self.open_livecam", app)
        with open(os.path.join(SRC, "txedit.py"), encoding="utf-8") as f:
            self.assertIn("a.open_livecam", f.read())


class FenetrePhoto(unittest.TestCase):
    def test_source_livecam(self):
        with open(os.path.join(SRC, "webcam.py"), encoding="utf-8") as f:
            w = f.read()
        self.assertIn('"livecam_cam_index"', w)              # caméra gardée à part de la webcam
        self.assertIn("Photo de LiveCam : {0}", w)


class DansHFImage(unittest.TestCase):
    def test_lance_puis_demande_si_absent(self):
        try:
            import app
        except (ImportError, OSError) as e:
            raise unittest.SkipTest(str(e))
        d = tempfile.mkdtemp()
        conf = os.path.join(d, "c.json")
        with open(conf, "w") as f:
            json.dump({"callsign": "F4GOP", "licence_ok": "1.0", "lang": "fr", "net_on": False}, f)
        gc.collect()
        with mock.patch.object(app, "CONF_PATH", conf):
            try:
                a = app.App()
            except Exception as e:
                raise unittest.SkipTest(str(e))
            try:
                exe = _prog(os.path.join(d, "LiveCam", "LiveCam.exe"))
                with mock.patch.object(livecam, "find", return_value=exe), \
                        mock.patch.object(livecam, "launch") as la:
                    a.open_livecam()
                la.assert_called_once_with(exe)
                self.assertEqual(a.conf["livecam_exe"], exe)
                # puis la fenêtre photo, comme la webcam, sur la caméra de LiveCam
                with mock.patch.object(a, "open_webcam") as ow:
                    a.update()
                    a.after(livecam.START_DELAY_MS + 100, a.quit)
                    a.mainloop()
                ow.assert_called_with("livecam")
                # LiveCam encore ouvert : la fenêtre photo directement, sans le relancer
                a._livecam_proc = mock.Mock(poll=mock.Mock(return_value=None))
                with mock.patch.object(a, "open_webcam") as ow, mock.patch.object(livecam, "launch") as la:
                    a.open_livecam()
                ow.assert_called_once_with("livecam")
                la.assert_not_called()
                a._livecam_proc = None
                # absent : on propose de l'indiquer ; « Non » -> rien n'est lancé
                with mock.patch.object(livecam, "find", return_value=None), \
                        mock.patch.object(app.messagebox, "askyesno", return_value=False) as ask, \
                        mock.patch.object(livecam, "launch") as la:
                    a.open_livecam()
                ask.assert_called_once()
                la.assert_not_called()
                # « Emplacement de LiveCam… » : choisi à la main, gardé et lancé
                with mock.patch.object(app.filedialog, "askopenfilename", return_value=exe), \
                        mock.patch.object(livecam, "launch") as la:
                    a.open_livecam(choose=True)
                la.assert_called_once_with(exe)
                # petit bouton caméra : sans LiveCam -> webcam directement ; avec -> menu de choix
                a.conf.pop("livecam_exe", None)
                a._livecam_found = None
                with mock.patch.object(a, "open_webcam") as ow, mock.patch.object(app.tk.Menu, "tk_popup") as pop:
                    a._cam_button()
                ow.assert_called_once_with()
                pop.assert_not_called()
                a.conf["livecam_exe"] = exe
                labels = []
                with mock.patch.object(app.tk.Menu, "tk_popup"), \
                        mock.patch.object(app.tk.Menu, "add_command",
                                          side_effect=lambda **k: labels.append(k["label"])):
                    a._cam_button()
                self.assertEqual(labels, ["Webcam normale", "LiveCam"])
            finally:
                a.destroy()


if __name__ == "__main__":
    unittest.main()
