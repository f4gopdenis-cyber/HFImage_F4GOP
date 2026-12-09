"""TxPix 0.44.13 : S-mètre d'un TS-890S / TS-990S lu par Hamlib (poste partagé avec HFImage) :
valeur brute (RAWSTR) + table du poste, pas le STRENGTH de Hamlib (~15 dB de trop)."""
import os
import socket
import sys
import threading
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import radio  # noqa: E402


def _serve(rawstr):
    s = socket.socket()
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind(("127.0.0.1", 0))
    s.listen()

    def h(c):
        f = c.makefile("rwb")
        for line in f:
            r = {"\\chk_vfo": "0", "l RAWSTR": rawstr, "l STRENGTH": "-24"}.get(line.decode().strip(), "RPRT 0")
            f.write((r + "\n").encode())
            f.flush()

    def loop():
        while True:
            c, _ = s.accept()
            threading.Thread(target=h, args=(c,), daemon=True).start()
    threading.Thread(target=loop, daemon=True).start()
    return s.getsockname()[1]


class TestSMetre(unittest.TestCase):
    def test_table(self):
        self.assertEqual(radio.s_text(radio.kenwood_db(8, "TS-990S")), "S2")
        self.assertEqual(radio.kenwood_db(35, "TS-890S"), 0)

    def test_kenwood_par_hamlib(self):
        port = _serve("8")
        r = radio.RigctlRig({"rig": "hamlib:2041"}, "127.0.0.1", port)     # TS-890S
        self.assertEqual(radio.s_text(r.smeter()), "S2")

    def test_autre_poste_strength(self):
        port = _serve("8")
        r = radio.RigctlRig({"rig": "hamlib:3073"}, "127.0.0.1", port)     # IC-7300
        self.assertEqual(r.smeter(), -24)

    def test_rawstr_refuse(self):
        port = _serve("RPRT -11")
        r = radio.RigctlRig({"rig": "hamlib:2039"}, "127.0.0.1", port)     # TS-990S
        self.assertEqual(r.smeter(), -24)


if __name__ == "__main__":
    unittest.main()
