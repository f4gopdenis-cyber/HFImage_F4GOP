"""2.69 : programme dans un dossier protégé (C:\\) : remplacement par un script avec droits administrateur."""
import os
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import updater  # noqa: E402


class MajAdmin(unittest.TestCase):
    def test_refus_reconnu(self):
        e = updater.InstallError("x", "p")
        e.__cause__ = PermissionError(13, "Access is denied")
        self.assertTrue(updater.access_denied(e))
        e2 = updater.InstallError("x", "p")
        e2.__cause__ = OSError(2, "No such file")
        self.assertFalse(updater.access_denied(e2))

    def test_script(self):
        s = updater.elevated_script(r"C:\HFImage_F4GOP.exe", r"C:\T\new.exe", 1234)
        self.assertIn('tasklist /FI "PID eq 1234"', s)
        self.assertIn(r'copy /Y "C:\T\new.exe" "C:\HFImage_F4GOP.exe"', s)
        self.assertIn(r'explorer.exe "C:\HFImage_F4GOP.exe"', s)        # relancé sans droits administrateur

    @unittest.skipUnless(sys.platform.startswith("win"), "Windows seulement")
    def test_script_windows(self):
        d = tempfile.mkdtemp()
        exe, new = os.path.join(d, "prog.exe"), os.path.join(d, "new.exe")
        open(exe, "wb").write(b"ancien")
        open(new, "wb").write(b"nouveau")
        bat = os.path.join(d, "u.cmd")
        p = subprocess.Popen(["cmd", "/c", "ping -n 2 127.0.0.1 >nul"])
        open(bat, "w").write(updater.elevated_script(exe, new, p.pid, launch=False))
        subprocess.run(["cmd", "/c", bat], timeout=60)
        self.assertEqual(open(exe, "rb").read(), b"nouveau")
        self.assertFalse(os.path.exists(new))

    def test_non_windows(self):
        with mock.patch.object(updater, "WIN", False):
            self.assertFalse(updater.install_elevated("x"))


if __name__ == "__main__":
    unittest.main()
