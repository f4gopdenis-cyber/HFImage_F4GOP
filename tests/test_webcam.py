"""2.78 : photo avec la webcam (comme TxPix 0.48), OpenCV téléchargé à la demande (camlib)."""
import gc
import hashlib
import io
import json
import os
import sys
import tempfile
import time
import unittest
import zipfile
from unittest import mock

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import camlib  # noqa: E402


def _wheel():
    b = io.BytesIO()
    with zipfile.ZipFile(b, "w") as z:
        z.writestr("cv2/__init__.py", "VERSION = 'faux'\n")
        z.writestr("cv2/opencv_videoio_ffmpeg4140_64.dll", b"x" * 1000)
        z.writestr("cv2/data/haarcascade_eye.xml", "<x/>")
        z.writestr("cv2/data/__init__.py", "")
        z.writestr("opencv_python_headless.libs/", "")
        z.writestr("opencv_python_headless-4.14.0.94.dist-info/METADATA", "x")
    return b.getvalue()


class Telechargement(unittest.TestCase):
    def test_install(self):
        data = _wheel()
        pin = ("9.9", "https://x.invalid/w.whl", hashlib.sha256(data).hexdigest(), 1)
        with tempfile.TemporaryDirectory() as d, mock.patch.object(camlib, "pin", lambda: pin), \
                mock.patch.object(camlib, "base_dir", lambda: d):
            self.assertFalse(camlib.installed())
            dest = camlib.install(fetch=lambda url: data)
            self.assertTrue(camlib.installed())
            names = sorted(os.listdir(os.path.join(dest, "cv2")))
            self.assertEqual(names, ["__init__.py", "data"])            # sans ffmpeg (-29 Mo)
            self.assertFalse(os.path.exists(os.path.join(dest, "opencv_python_headless-4.14.0.94.dist-info")))

    def test_empreinte(self):
        pin = ("9.9", "https://x.invalid/w.whl", "0" * 64, 1)
        with tempfile.TemporaryDirectory() as d, mock.patch.object(camlib, "pin", lambda: pin), \
                mock.patch.object(camlib, "base_dir", lambda: d):
            with self.assertRaises(ValueError):
                camlib.install(fetch=lambda url: _wheel())
            self.assertFalse(camlib.installed())

    def test_versions(self):
        for k, (ver, url, sha, mb) in camlib.PINS.items():
            self.assertIn(ver, url)
            self.assertEqual(len(sha), 64)
            self.assertTrue(url.startswith("https://files.pythonhosted.org/"))
            self.assertIn("win_amd64" if k.startswith("win") else "x86_64", url)


class FauxCv2:
    CAP_DSHOW = CAP_MSMF = CAP_PROP_FRAME_WIDTH = CAP_PROP_FRAME_HEIGHT = INTER_AREA = COLOR_BGR2RGB = 0

    class VideoCapture:
        def __init__(self, idx, *a):
            self.idx = idx

        def isOpened(self):
            return self.idx == 0

        def read(self):
            time.sleep(0.01)
            fr = np.zeros((480, 640, 3), np.uint8)
            fr[:, :320] = (0, 0, 255)                   # BGR : moitié gauche rouge
            return True, fr

        def set(self, *a):
            pass

        def release(self):
            pass

    @staticmethod
    def setLogLevel(n):
        pass

    @staticmethod
    def resize(fr, size, interpolation=0):
        from PIL import Image
        return np.array(Image.fromarray(fr).resize(size))

    @staticmethod
    def flip(a, k):
        return a[:, ::-1]

    @staticmethod
    def cvtColor(a, code):
        return a[:, :, ::-1].copy()


class Fenetre(unittest.TestCase):
    def setUp(self):
        gc.collect()
        try:
            import app
        except (ImportError, OSError) as e:
            raise unittest.SkipTest(str(e))
        self.app = app
        self.d = tempfile.mkdtemp()
        self.conf = os.path.join(self.d, "c.json")
        with open(self.conf, "w") as f:
            json.dump({"callsign": "F4GOP", "licence_ok": "1.0", "lang": "fr", "net_on": False}, f)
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

    def pump(self, s):
        t = time.time()
        while time.time() - t < s:
            self.a.update()
            time.sleep(0.02)

    def test_photo_onglet_tx(self):
        import webcam
        a = self.a
        loaded = []
        a.load_image = loaded.append
        w = webcam.WebcamWindow(a, FauxCv2, os.path.join(self.d, "Webcam"))
        self.pump(1.0)
        self.assertEqual(w.cams, [0])
        w.v_count.set(False)
        w.take()
        self.assertIsNotNone(w.still)
        self.assertEqual(w.still.size, (640, 480))
        self.assertEqual(w.still.getpixel((10, 10)), (255, 0, 0))   # jamais en miroir : rouge à gauche
        w.use()
        self.assertEqual(len(loaded), 1)
        self.assertTrue(os.path.isfile(loaded[0]) and loaded[0].endswith(".jpg"))

    def test_proposition_telechargement(self):
        a = self.a
        with mock.patch.object(camlib, "load", lambda: None), \
                mock.patch("app.messagebox.askyesno", return_value=False) as ask:
            a.open_webcam()
        ask.assert_called_once()
        self.assertFalse(getattr(a, "_cam_busy", False))


class PetitBouton(Fenetre):
    test_photo_onglet_tx = test_proposition_telechargement = None

    """2.79 : petit bouton webcam à côté de « Fréquence ▾ » (plus de bouton dans la barre TX)."""

    def test_bouton(self):
        a = self.a
        self.assertTrue(str(a.bt_cam.cget("image")))                 # icône dessinée
        texts = []

        def walk(w):
            for c in w.winfo_children():
                try:
                    texts.append(str(c.cget("text")))
                except Exception:
                    pass
                walk(c)
        walk(a.tab_tx)
        self.assertNotIn("Webcam…", texts)
        with mock.patch.object(a, "open_webcam") as ow:
            a.bt_cam.configure(command=a.open_webcam)
            a.bt_cam.invoke()
        ow.assert_called_once()
