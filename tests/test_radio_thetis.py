"""TxPix 0.46.20 : Thetis / PowerSDR reconnu, PTT par ZZTX1; / ZZTX0; (rapport de N9LV)."""
import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import radio  # noqa: E402


class FakeSerial:
    """Port série simulé : répond comme Thetis (zz=True) ou comme un vrai TS-2000."""

    def __init__(self, zz, ident="ID019;"):
        self.zz, self.ident = zz, ident
        self.out, self.sent = b"", []

    def reset_input_buffer(self):
        self.out = b""

    @property
    def in_waiting(self):
        return len(self.out)

    def read(self, n=1):
        r, self.out = self.out[:n], self.out[n:]
        return r

    def write(self, b):
        c = b.decode()
        self.sent.append(c)
        if c == "ID;":
            self.out += self.ident.encode()
        elif c == "FA;":
            self.out += b"FA00007058000;"
        elif c == "ZZFA;":
            self.out += b"ZZFA00007058000;" if self.zz else b"?;"

    def flush(self):
        pass

    def close(self):
        pass


def rig_with(ser):
    with mock.patch.object(radio, "open_port", lambda cfg: ser):
        return radio.KenwoodRig({"port": "COM1", "baud": 115200})


class TestThetis(unittest.TestCase):
    def test_thetis_ptt_zz(self):
        ser = FakeSerial(zz=True)
        r = rig_with(ser)
        self.assertTrue(r.zz)
        self.assertEqual(r.model, "TS-2000")
        r.ptt(True)
        r.ptt(False)
        self.assertEqual(ser.sent[-2:], ["ZZTX1;", "ZZTX0;"])

    def test_vrai_ts2000(self):
        ser = FakeSerial(zz=False)
        r = rig_with(ser)
        self.assertFalse(r.zz)
        r.ptt(True)
        r.ptt(False)
        self.assertEqual(ser.sent[-2:], ["TX;", "RX;"])       # 0.47.10 : TS-2000 : « TX; »

    def test_ts990_sans_essai(self):
        ser = FakeSerial(zz=False, ident="ID022;")
        r = rig_with(ser)
        self.assertNotIn("ZZFA;", ser.sent)
        r.ptt(True, rear=False)
        self.assertEqual(ser.sent[-1], "TX0;")


if __name__ == "__main__":
    unittest.main()
