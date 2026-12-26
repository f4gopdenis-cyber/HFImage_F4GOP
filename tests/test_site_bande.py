"""3.00 (PD2F) : la bande de réception est gardée avec chaque image et écrite dans list.txt."""
import gc
import json
import os
import sys
import tempfile
import time
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from PIL import Image  # noqa: E402

from test_site_resync import Ftp  # noqa: E402


class SiteBande(unittest.TestCase):
    def setUp(self):
        gc.collect()
        try:
            import app
        except (ImportError, OSError) as e:
            raise unittest.SkipTest(str(e))
        self.app = app
        self.d = tempfile.mkdtemp()
        conf = os.path.join(self.d, "c.json")
        with open(conf, "w") as f:
            json.dump({"callsign": "PD2F", "licence_ok": "1.0", "lang": "fr", "net_on": False,
                       "folder": self.d, "web_on": True}, f)
        self.p = mock.patch.object(app, "CONF_PATH", conf)
        self.p.start()
        try:
            self.a = app.App()
        except Exception as e:
            self.p.stop()
            raise unittest.SkipTest(str(e))
        a = self.a
        a.update()
        a.gal_store = app.gallery.GalleryStore(self.d)
        a.web.state_path = os.path.join(self.d, "web.json")
        a.web.state = {"rx": [], "tx": []}
        self.sent = []
        cfg = {"host": "ftp.example.org", "count": 20, "call": "PD2F"}
        self.ps = [mock.patch.object(a, "_web_cfg", return_value=cfg),
                   mock.patch.object(a.web, "add", lambda cfg, kind, path, cap: self.sent.append(cap))]
        for p in self.ps:
            p.start()

    def tearDown(self):
        for p in self.ps:
            p.stop()
        self.a._closing = True
        self.a.destroy()
        self.a = None
        gc.collect()
        self.p.stop()

    def _receive(self, call, iid, from_file=False, **extra):
        p = os.path.join(self.d, f"{call}.png")
        Image.new("RGB", (80, 60), "green").save(p)
        self.a._got_image(dict({"id": iid, "call": call, "size": 100, "fmt": "png", "crc": iid}, **extra),
                          p, p, "DATAC1-HYB", from_file)
        return p

    def test_bande_gardee_apres_changement_de_frequence(self):
        a = self.a
        a._qsy(7_058_000, "LSB")                              # sans CAT : menu « Fréquence »
        self._receive("DG2BRT", 1)
        self.assertTrue(self.sent[-1].endswith("  DATAC1-HYB  40 m"), self.sent)
        a._qsy(3_733_000, "LSB")
        self._receive("F4GOP", 2)
        a.gal_store = self.app.gallery.GalleryStore(self.d)   # relue sur le disque
        rx, _tx = a._web_recent()
        ftp = Ftp()
        with mock.patch.object(self.app.websync.hybrid, "_ftp_connect", lambda cfg, **k: ftp):
            a.web._do("sync", {"count": 20, "call": "PD2F"}, None, (rx, []), None)
        lines = ftp.files["list.txt"].decode().splitlines()
        self.assertRegex(lines[0], r"^F4GOP  \d{4}-\d\d-\d\d \d\d:\d\d UTC  DATAC1-HYB  80 m$")
        self.assertRegex(lines[1], r"^DG2BRT  \d{4}-\d\d-\d\d \d\d:\d\d UTC  DATAC1-HYB  40 m$")

    def test_clic_droit_garde_heure_et_bande(self):
        a = self.a
        a.rig_freq = 7_058_000
        self._receive("DG2BRT", 1)
        e = a.gal_store.items[0]
        e["t"] = 1_000_000_000
        a.rig_freq = 3_733_000
        a.gallery_show(e)
        self.assertTrue(a.web_upload_shown())
        self.assertEqual(self.sent[-1], "DG2BRT  2001-09-09 01:46 UTC  DATAC1-HYB  40 m")

    def test_hybride_frequence_de_l_annonce(self):
        a = self.a
        a.rig_freq = 7_058_000
        a.v_hauto.set(True)
        saved = []
        eng = mock.Mock(last={"snr": 5}, save_hybrid=lambda h, data, m: saved.append(h))

        def download(*_a, **_k):
            a.rig_freq = 3_733_000                            # changement pendant le téléchargement
            return b"x"
        with mock.patch.object(self.app.hybrid, "download_retry", download):
            a._hybrid_announce(eng, {"id": 3, "call": "DG2BRT", "url": "u", "size": 1, "crc": 1}, "DATAC1")
            t = time.time()
            while not saved and time.time() - t < 5:
                time.sleep(0.02)
        self._receive("DG2BRT", 3, freq=saved[0]["freq"])
        self.assertTrue(self.sent[-1].endswith("  40 m"), self.sent)

    def test_frequence_transmise_par_le_moteur(self):
        got = []
        eng = self.app.engine.RxEngine.__new__(self.app.engine.RxEngine)
        eng._save = lambda res, mode: got.append(res[0])
        eng.save_hybrid({"id": 1, "call": "A", "crc": 1, "fmt": "png", "url": "u", "freq": 7_058_000}, b"x", "DATAC1")
        self.assertEqual(got[0]["freq"], 7_058_000)

    def test_bandes_reconnues(self):
        for mhz, band in ((3.733, "80 m"), (3.845, "80 m"), (7.058, "40 m"), (7.25, "40 m"), (144.5, "2 m"),
                          (433.45, "70 cm"), (100.0, ""), (7.35, "")):
            self.assertEqual(self.app.audio.band_of(int(mhz * 1e6)), band, mhz)

    def test_frequence_inconnue(self):
        a = self.a
        a.rig_freq = None
        self._receive("DG2BRT", 1)
        self.assertTrue(self.sent[-1].endswith("  DATAC1-HYB"))
        a.rig_freq = 7_058_000
        self._receive("F4FCE", 2, from_file=True)             # fichier WAV : bande inconnue
        self.assertTrue(self.sent[-1].endswith("  DATAC1-HYB"))
        self.assertTrue(all(c.endswith("DATAC1-HYB") for _p, c in a._web_recent()[0]))

    def test_images_d_avant_la_3_00(self):
        a = self.a
        p = os.path.join(self.d, "a.png")
        Image.new("RGB", (80, 60)).save(p)
        a.gal_store.items = [{"t": 1_000_000_000, "dir": "rx", "call": "DG2BRT", "mode": "DATAC1", "file": p}]
        cap = "DG2BRT  2001-09-09 01:46 UTC  DATAC1"
        self.assertEqual(a._web_recent()[0][0][1], cap)
        a.web.state["rx"] = [{"caption": cap + "  40 m"}]     # bande déjà en ligne : gardée
        self.assertEqual(a._web_recent()[0][0][1], cap + "  40 m")


if __name__ == "__main__":
    unittest.main()
