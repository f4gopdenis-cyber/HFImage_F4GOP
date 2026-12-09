"""0.48.14 : poste partagé (Hamlib rigctld) : un Kenwood en direct garde le même port série qu'en direct."""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import radio  # noqa: E402


def args_for(rig, **over):
    cfg = dict(radio.DEFAULTS, rig=rig, port="COM3", baud=115200, share=True)
    cfg.update(over)
    seen = {}

    class P:
        def __init__(self, a, **k):
            seen["args"] = a

        def poll(self):
            return None
    obj = radio.HamlibRig.__new__(radio.HamlibRig)
    obj.proc, obj.logf, obj.logpath = None, None, os.devnull
    old_popen, old_free, old_kill = radio.subprocess.Popen, radio._port_free, radio._kill_with_us
    radio.subprocess.Popen, radio._port_free, radio._kill_with_us = P, (lambda p: True), (lambda p: None)
    try:
        obj._start("rigctld", cfg, 2041, None)
    finally:
        radio.subprocess.Popen, radio._port_free, radio._kill_with_us = old_popen, old_free, old_kill
    return " ".join(seen["args"])


def key_of(model):
    for k, (mfg, mod) in radio._BY_ID.items():
        if mfg == "Kenwood" and mod == model:
            return "hamlib:%d" % k
    raise KeyError(model)


class TestPartage(unittest.TestCase):
    def test_kenwood_sans_controle_de_flux(self):
        a = args_for(key_of("TS-890S"))
        self.assertIn("serial_handshake=None", a)
        self.assertIn("-t 4532", a)

    def test_choix_de_l_om_respecte(self):
        a = args_for(key_of("TS-890S"), handshake="hardware")
        self.assertIn("serial_handshake=Hardware", a)
        self.assertNotIn("serial_handshake=None", a)

    def test_autres_postes_inchanges(self):
        icom = next("hamlib:%d" % k for k, (m, mod) in radio._BY_ID.items() if m == "Icom" and mod == "IC-7300")
        self.assertNotIn("serial_handshake", args_for(icom))


if __name__ == "__main__":
    unittest.main()
