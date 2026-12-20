"""2.96 (F4GOP, IC-9700) : « DATA auto » en FM. Hamlib répondait « FM-D » mais le poste restait
en FM. HFImage relit le poste par CI-V (1A 06) et, si besoin, envoie lui-même la commande
Icom « mode DATA » (1A 06 01 filtre), puis 1A 06 00 00 au retour en FM."""
import os
import sys
import threading
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import radio  # noqa: E402


class FakeIcom(radio.RigctlRig):
    """IC-9700 derrière rigctld 4.7.2 : « M PKTFM » est accepté et le cache de Hamlib dit « FM-D »,
    mais le poste reste en FM (hamlib_ok=False) ; ou il passe vraiment en FM-D (hamlib_ok=True).
    accepts=False : le poste refuse aussi la commande directe."""

    def __init__(self, hamlib_ok=False, accepts=True):
        self.model, self.icom_civ = "Icom IC-9700", 0xA2
        self.lock = threading.Lock()
        self.m, self.data, self.width = "FM", False, 10000
        self.hamlib_ok, self.accepts = hamlib_ok, accepts
        self.sent, self.civ_sent = [], []

    def _ok(self, c):
        self.sent.append(c)
        if c.startswith("M "):
            want = c.split()[1]
            self.m = "FM"
            if want == "PKTFM" and self.hamlib_ok:
                self.data = True
            if want == "FM" and self.hamlib_ok:
                self.data = False
        return True

    def cmd(self, c, nlines=1, raw=False):
        return [self.mode(), str(self.width)]

    def mode(self):
        return "FM-D" if self.data else self.m

    def _civ(self, body, timeout=4.0):
        self.civ_sent.append(list(body))
        if body[:3] == [0x1A, 0x06, 0x01] and self.accepts:
            self.data = True
        elif body == [0x1A, 0x06, 0x00, 0x00]:
            self.data = False


class TestIcomFmData(unittest.TestCase):
    def setUp(self):
        p = mock.patch.object(radio.time, "sleep", lambda s: None)
        p.start()
        self.addCleanup(p.stop)

    def test_hamlib_ment_commande_directe(self):
        r = FakeIcom(hamlib_ok=False)
        ok, msg = r.set_mode("data")
        self.assertTrue(ok, msg)
        self.assertTrue(r.data)
        self.assertIn("directe", msg)
        self.assertEqual(r.civ_sent, [[0x1A, 0x06, 0x01, 2]])  # filtre du poste gardé (FIL2, 10 kHz)
        r.set_voice("FM")
        self.assertFalse(r.data)
        self.assertIn([0x1A, 0x06, 0x00, 0x00], r.civ_sent)

    def test_commande_directe_toujours(self):
        """2.97 : même quand Hamlib semble avoir réussi, la commande Icom part (sa relecture ment)."""
        r = FakeIcom(hamlib_ok=True)
        ok, msg = r.set_mode("data")
        self.assertTrue(ok)
        self.assertIn("directe", msg)
        self.assertEqual(r.civ_sent, [[0x1A, 0x06, 0x01, 2]])
        r.set_voice("FM")
        self.assertFalse(r.data)

    def test_poste_refuse(self):
        r = FakeIcom(accepts=False)
        ok, msg = r.set_mode("data")
        self.assertFalse(ok)
        self.assertIn("se relit en FM", msg)

    def test_bls_inchangee(self):
        r = FakeIcom()
        r.m = "USB"
        r.set_mode("data")
        self.assertEqual(r.sent, ["M PKTUSB -1"])
        self.assertEqual(r.civ_sent, [])

    def test_sans_adresse_civ(self):
        r = FakeIcom()
        r.icom_civ = None
        r.set_mode("data")
        self.assertEqual(r.sent, ["M PKTFM -1"])
        self.assertEqual(r.civ_sent, [])


if __name__ == "__main__":
    unittest.main()
