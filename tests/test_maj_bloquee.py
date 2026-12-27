"""3.03 (F6DHA, WinError 225 avec Bitdefender) : une nouvelle version bloquée ou qui ne démarre pas ne
remplace jamais celle qui marche."""
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import i18n  # noqa: E402
import updater  # noqa: E402

WIN = sys.platform.startswith("win")


def virus(*a, **k):
    e = OSError(225, "le fichier contient un virus")
    e.winerror = 225
    raise e


class MajBloquee(unittest.TestCase):
    def setUp(self):
        self.prog = tempfile.mkdtemp()
        self.exe = os.path.join(self.prog, "HFImage_F4GOP" + (".exe" if WIN else ""))
        self.new = os.path.join(tempfile.mkdtemp(), "HFImage_F4GOP_9.99" + (".exe" if WIN else ""))
        for path, data in ((self.exe, b"ancien"), (self.new, b"nouveau")):
            with open(path, "wb") as f:
                f.write(data)
        for p in (mock.patch.object(updater, "frozen", return_value=True),
                  mock.patch.object(updater.sys, "executable", self.exe),
                  mock.patch.object(updater.time, "sleep")):
            p.start()
            self.addCleanup(p.stop)

    def ancien_seul(self):
        with open(self.exe, "rb") as f:
            self.assertEqual(f.read(), b"ancien")
        self.assertEqual(os.listdir(self.prog), [os.path.basename(self.exe)])

    def popen(self, **kw):
        return mock.patch.object(updater.subprocess, "Popen", **kw)

    def test_essai_bloque_par_antivirus(self):
        with self.popen(side_effect=virus), self.assertRaises(updater.BlockedError) as c:
            updater.try_new(self.new)
        self.assertTrue(c.exception.virus)
        self.ancien_seul()

    def test_essai_en_echec(self):
        with self.popen() as po, self.assertRaises(updater.BlockedError) as c:
            po.return_value.wait.return_value = 1
            updater.try_new(self.new)
        self.assertFalse(c.exception.virus)
        self.ancien_seul()

    def test_essai_sans_reponse(self):
        with self.popen() as po, self.assertRaises(updater.BlockedError):
            po.return_value.wait.side_effect = [updater.subprocess.TimeoutExpired("x", 1), 0]
            updater.try_new(self.new, timeout=1)
        po.return_value.kill.assert_called_once()
        self.ancien_seul()

    def test_essai_reel_fichier_illisible(self):
        """Vrai lancement : Windows (ou Linux) refuse un fichier qui n'est pas un programme."""
        with self.assertRaises(updater.BlockedError):
            updater.try_new(self.new)
        self.ancien_seul()

    def test_essai_puis_installation(self):
        with self.popen() as po:
            po.return_value.wait.return_value = 0
            updater.try_new(self.new)
            self.assertEqual(po.call_args[0][0][1], updater.TRY_ARG)
            with open(self.exe, "rb") as f:
                self.assertEqual(f.read(), b"ancien")           # rien de remplacé pendant l'essai
            self.assertTrue(updater.install(self.new))
        with open(self.exe, "rb") as f:
            self.assertEqual(f.read(), b"nouveau")
        self.assertEqual(sorted(os.listdir(self.prog)),
                         sorted([os.path.basename(self.exe), os.path.basename(self.exe) + ".old"]))
        updater.cleanup()
        self.assertEqual(os.listdir(self.prog), [os.path.basename(self.exe)])

    def test_bloquee_au_dernier_moment(self):
        with self.popen(side_effect=virus), self.assertRaises(updater.BlockedError) as c:
            updater.install(self.new)
        self.assertTrue(c.exception.virus)
        self.ancien_seul()

    def test_bloquee_et_deja_supprimee(self):
        def quarantaine(*a, **k):
            os.remove(self.exe)
            virus()
        with self.popen(side_effect=quarantaine), self.assertRaises(updater.BlockedError):
            updater.install(self.new)
        self.ancien_seul()

    def test_dossier_protege(self):
        """Copie impossible à côté du programme : essai fait sur le fichier téléchargé."""
        with mock.patch.object(updater.shutil, "copyfile", side_effect=PermissionError(13, "refus")), \
                self.popen() as po:
            po.return_value.wait.return_value = 0
            updater.try_new(self.new)
            self.assertEqual(po.call_args[0][0][0], self.new)
            with self.assertRaises(updater.InstallError) as c:
                updater.install(self.new)
        self.assertTrue(updater.access_denied(c.exception))
        self.ancien_seul()


class Divers(unittest.TestCase):
    def test_numero_affiche(self):
        self.assertEqual(updater.version_text("v3.03"), "3.03")
        self.assertEqual(updater.version_text("v0.19.1"), "0.19.1")
        self.assertTrue(updater.newer("3.10", "3.03"))

    def test_messages_traduits(self):
        src = os.path.dirname(updater.__file__)
        with open(os.path.join(src, "app.py"), encoding="utf-8") as f:
            code = f.read()
        self.assertIn("updater.TRY_ARG in sys.argv", code)
        old = i18n.get_lang()
        self.addCleanup(i18n.set_lang, old)
        textes = ["Vérification de la nouvelle version avant de l'installer…",
                  "Mise à jour non installée : votre version reste en place",
                  "Windows ou l'antivirus a bloqué la nouvelle version {0}. Rien n'a été remplacé : HFImage {1} reste en "
                  "place et continue de marcher.\n\nC'est peut-être une fausse alerte. Notez le nom de l'alerte affichée "
                  "par l'antivirus et envoyez-le à F4GOP.",
                  "La nouvelle version {0} n'a pas démarré sur ce PC ({2}). Rien n'a été remplacé : HFImage {1} reste en "
                  "place et continue de marcher."]
        for lang in ("en", "de", "es", "it", "ru", "zh"):
            i18n.set_lang(lang)
            for t in textes:
                r = i18n.tr(t)
                self.assertNotEqual(r, t, (lang, t))
                for k in ("{0}", "{1}", "{2}"):
                    self.assertEqual(k in t, k in r, (lang, t))


if __name__ == "__main__":
    unittest.main()
