"""TxPix 0.44.6 : OmniRig (COM) ne doit être appelé que depuis le fil qui l'a créé.
Faux OmniRig strict, comme le vrai : un appel d'un autre fil -> erreur « marshalled for a different thread »."""
import os
import sys
import threading
import types
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))


class _Rig:
    def __init__(self):
        object.__setattr__(self, "_tid", threading.get_ident())
        object.__setattr__(self, "_v", dict(Freq=7058000, Mode=0x4000000, Tx=0x200000, RigType="TS-590"))

    def _chk(self):
        if threading.get_ident() != object.__getattribute__(self, "_tid"):
            raise OSError(-2147417842, "The application called an interface that was marshalled "
                                       "for a different thread.")

    def __getattr__(self, k):
        self._chk()
        v = object.__getattribute__(self, "_v")
        if k == "SetSimplexMode":
            return lambda hz: v.__setitem__("Freq", hz)
        return v[k]

    def __setattr__(self, k, val):
        self._chk()
        object.__getattribute__(self, "_v")[k] = val


class TestOmniRigFil(unittest.TestCase):
    def setUp(self):
        ct = types.ModuleType("comtypes")
        ct.CoInitialize = lambda: None
        cl = types.ModuleType("comtypes.client")
        cl.CreateObject = lambda name, dynamic=True: types.SimpleNamespace(Rig1=_Rig(), Rig2=_Rig())
        ct.client = cl
        self._old = {k: sys.modules.get(k) for k in ("comtypes", "comtypes.client")}
        sys.modules["comtypes"], sys.modules["comtypes.client"] = ct, cl

    def tearDown(self):
        for k, v in self._old.items():
            if v is None:
                sys.modules.pop(k, None)
            else:
                sys.modules[k] = v

    def test_appels_depuis_un_autre_fil(self):
        import radio
        r = radio.OmniRigRig({}, 1)
        try:
            self.assertEqual(r.freq(), 7058000)
            res = {}

            def emission():
                try:
                    res["mode"] = r.set_mode("data")
                    r.ptt(True)
                    r.ptt(False)
                    res["lu"] = r.mode()
                except Exception as e:
                    res["err"] = e
            t = threading.Thread(target=emission)
            t.start()
            t.join(10)
            self.assertNotIn("err", res)
            self.assertTrue(res["mode"][0])
            self.assertEqual(res["lu"], "DIG-L")
        finally:
            r.close()


if __name__ == "__main__":
    unittest.main()
