"""2.74 (VK6NJP, pour les SWL) : l'image TX mise en ligne (image1) sans émettre, comme EasyPal."""
import gc
import json
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import websync  # noqa: E402
from PIL import Image  # noqa: E402


class Ftp:
    def __init__(self):
        self.files = {}

    def cwd(self, d):
        pass

    def storbinary(self, cmd, f, *a, **k):
        self.files[cmd.split(" ", 1)[1]] = f.read()

    def nlst(self):
        return list(self.files)

    def delete(self, n):
        pass

    def rename(self, a, b):
        pass

    def quit(self):
        pass


class EnvoiFtp(unittest.TestCase):
    def test_image1(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "tx.png")
            Image.new("RGB", (80, 60), (0, 90, 200)).save(p)
            ftp, logs = Ftp(), []
            w = websync.WebSync(os.path.join(d, "state.json"), log=logs.append)
            with mock.patch.object(websync.hybrid, "_ftp_connect", lambda cfg, **k: ftp):
                w._do("img", {"count": 20, "call": "SWL6ERIC"}, "info", p, "SWL6ERIC  2026-12-09 10:00 UTC")
            self.assertIn("image1", ftp.files)                   # lue par Digi-Sites / Sites des stations
            self.assertNotIn("TX1.jpg", ftp.files)
            self.assertEqual(w.state["rx"][0]["caption"], "SWL6ERIC  2026-12-09 10:00 UTC")
            self.assertIn("image TX mise en ligne", logs[-1])


class Bouton(unittest.TestCase):
    def setUp(self):
        gc.collect()
        try:
            import app
        except (ImportError, OSError) as e:
            raise unittest.SkipTest(str(e))
        d = tempfile.mkdtemp()
        self.conf = os.path.join(d, "c.json")
        with open(self.conf, "w") as f:
            json.dump({"callsign": "SWL6ERIC", "licence_ok": "1.0", "lang": "en", "net_on": False,
                       "web_own": True, "web_host": "ftp.example.org"}, f)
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

    def test_sans_image(self):
        with mock.patch("app.messagebox.showinfo") as box:
            self.assertFalse(self.a.web_upload_tx())
        box.assert_called_once()

    def test_envoi(self):
        a = self.a
        a.src_img = Image.new("RGB", (320, 240), (200, 50, 50))
        got = []
        with mock.patch.object(a.web, "add", lambda cfg, kind, path, cap: got.append((cfg, kind, path, cap))):
            self.assertTrue(a.web_upload_tx())
        cfg, kind, path, cap = got[0]
        self.assertEqual(kind, "info")
        self.assertEqual(cfg["host"], "ftp.example.org")
        self.assertTrue(os.path.exists(path))
        self.assertTrue(cap.startswith("SWL6ERIC  ") and cap.endswith("UTC"))
