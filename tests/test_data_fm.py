"""2.95 (M0GRY) : « DATA auto » en FM : FM -> FM-DATA avant d'émettre, retour en FM après
(SSTV numérique en FM sur 144 MHz). Avant, le poste restait en FM (« mode laissé tel quel »)."""
import os
import sys
import threading
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import radio  # noqa: E402

# codes Kenwood -> lettre lue par OM0 / SF0
KCODE = {"1": "LSB", "2": "USB", "4": "FM", "C": "LSB-DATA1", "D": "USB-DATA1", "E": "FM-DATA1"}


class FakeKenwood(radio.KenwoodRig):
    """Kenwood simulé : retient les commandes et le mode."""

    def __init__(self, model, code="4"):
        self.model, self.code, self.sent, self.data = model, code, [], False
        self.lock = threading.Lock()

    def write(self, cmd):
        self.sent.append(cmd)
        if cmd.startswith("OM0"):
            self.code = cmd[3]
        elif cmd.startswith("MD"):
            self.code = cmd[2]
        elif cmd.startswith("DA"):
            self.data = cmd[2] == "1"
        elif cmd.startswith("SF0"):
            self.code = cmd[14]

    def query(self, cmd, timeout=0.6):
        if cmd == "SF0;":
            return "SF000014233000" + self.code + ";"
        return "OM0" + self.code + ";"

    def mode(self):
        m = KCODE[self.code]
        if self.data and m in ("LSB", "USB", "FM"):        # TS-590… : MD + DA
            m += "-DATA1"
        return m


class FakeRigctl(radio.RigctlRig):
    def __init__(self, mode):
        self.m, self.sent, self.model = mode, [], "IC-9700"

    def _ok(self, c):
        self.sent.append(c)
        if c.startswith("M "):
            self.m = c.split()[1]
        return True

    def mode(self):
        return self.m


class FakeFlrig(radio.FlrigRig):
    def __init__(self, mode, modes):
        self.lock = threading.Lock()
        rig = mock.Mock()
        rig.get_modes.return_value = modes
        rig.get_mode.side_effect = lambda: self.m
        rig.set_mode.side_effect = lambda m: setattr(self, "m", m)
        self.srv = mock.Mock(rig=rig)
        self.m = mode


class TestFmData(unittest.TestCase):
    def setUp(self):
        p = mock.patch.object(radio.time, "sleep", lambda s: None)
        p.start()
        self.addCleanup(p.stop)

    def test_is_fm(self):
        for m in ("FM", "NFM", "FM-DATA1", "PKTFM", "DATA-FM", "FM-D"):
            self.assertTrue(radio.RigBase.is_fm(m), m)
        for m in ("USB", "LSB-DATA1", "PKTUSB", "WFM", "AM", None):
            self.assertFalse(radio.RigBase.is_fm(m), m)

    def test_voice_ok(self):
        v = radio.RigBase.voice_ok
        self.assertTrue(v("FM", "FM"))
        self.assertFalse(v("FM-DATA1", "FM"))
        self.assertFalse(v("PKTFM", "FM"))
        self.assertFalse(v("USB", "FM"))
        self.assertTrue(v("LSB", "LSB"))
        self.assertFalse(v("FM", "USB"))

    def test_kenwood_fm_data_et_retour(self):
        for model in ("TS-990S", "TS-890S", "TS-590SG"):
            r = FakeKenwood(model)
            ok, msg = r.set_mode("data")
            self.assertTrue(ok, (model, msg))
            self.assertEqual(r.mode(), "FM-DATA1", model)
            r.set_voice("FM")
            self.assertEqual(r.mode(), "FM", model)

    def test_kenwood_bls_inchangee(self):
        r = FakeKenwood("TS-990S", "1")
        self.assertTrue(r.set_mode("data")[0])
        self.assertEqual(r.mode(), "LSB-DATA1")

    def test_hamlib_pktfm(self):
        r = FakeRigctl("FM")
        ok, _ = r.set_mode("data")
        self.assertTrue(ok)
        self.assertEqual(r.sent, ["M PKTFM -1"])
        r.set_voice("FM")
        self.assertEqual(r.m, "FM")
        r = FakeRigctl("LSB")
        r.set_mode("data")
        self.assertEqual(r.sent, ["M PKTLSB -1"])

    def test_flrig_fm_d(self):
        r = FakeFlrig("FM", ["LSB", "USB", "FM", "FM-D", "USB-D"])
        ok, _ = r.set_mode("data")
        self.assertTrue(ok)
        self.assertEqual(r.m, "FM-D")

    def test_liaisons_sans_fm_data(self):
        self.assertFalse(radio.OmniRigRig.fm_data)
        self.assertFalse(radio.TciRig.fm_data)
        for c in (radio.KenwoodRig, radio.RigctlRig, radio.HamlibRig, radio.FlrigRig):
            self.assertTrue(c.fm_data, c)


class TestAppFm(unittest.TestCase):
    """_data_auto_on / _data_auto_off d'HFImage avec un poste en FM."""

    def setUp(self):
        p = mock.patch.object(radio.time, "sleep", lambda s: None)
        p.start()
        self.addCleanup(p.stop)
        import app as hfapp
        p2 = mock.patch.object(hfapp.time, "sleep", lambda s: None)
        p2.start()
        self.addCleanup(p2.stop)
        a = hfapp.App.__new__(hfapp.App)
        a.logs = []
        a.ui = lambda f, *x: f(*x)
        a.log = lambda t: a.logs.append(t)
        a.log_exc = lambda *x: a.logs.append(repr(x))
        a.data_policy = lambda: "auto"
        a._rig_kick = threading.Event()
        self.app = a

    def test_fm_vers_fm_data_puis_fm(self):
        r = FakeRigctl("FM")
        back = self.app._data_auto_on(r, {})
        self.assertEqual(back, "FM")
        self.assertEqual(r.m, "PKTFM")
        self.app._data_auto_off(r, back)
        self.assertEqual(r.m, "FM")
        self.assertTrue(any(t.endswith(" FM.") for t in self.app.logs), self.app.logs)

    def test_omnirig_fm_laisse(self):
        r = mock.Mock(spec=radio.OmniRigRig)
        r.mode.return_value = "FM"
        r.is_data, r.is_fm = radio.RigBase.is_data, radio.RigBase.is_fm
        r.fm_data, r.model, r.kind = False, "OmniRig 1", "omnirig"
        self.assertIsNone(self.app._data_auto_on(r, {}))
        r.set_mode.assert_not_called()
        self.assertTrue(any("FM-DATA" in t for t in self.app.logs))


if __name__ == "__main__":
    unittest.main()
