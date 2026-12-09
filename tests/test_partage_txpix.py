"""2.75 : partage du poste avec TxPix (comme TxPix 0.43.1, dans l'autre sens) : port COM pris par
TxPix qui partage le poste -> HFImage passe par lui ; PTT DTR/RTS -> CAT ; attente si TxPix émet."""
import os
import socket
import sys
import threading
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import radio  # noqa: E402


def _serve(state):
    s = socket.socket()
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind(("127.0.0.1", 0))
    s.listen()

    def h(c):
        f = c.makefile("rwb")
        for line in f:
            q = line.decode().strip()
            r = {"\\chk_vfo": "0", "f": "7058000", "t": state["t"]}.get(q, "RPRT 0")
            f.write((r + "\n").encode())
            f.flush()

    def loop():
        while True:
            c, _ = s.accept()
            threading.Thread(target=h, args=(c,), daemon=True).start()
    threading.Thread(target=loop, daemon=True).start()
    return s.getsockname()[1]


def _stub():
    try:
        import app
    except (ImportError, OSError) as e:
        raise unittest.SkipTest(str(e))
    logs = []

    class Stub:
        TX_SHARE = app.App.TX_SHARE
        _share_up = app.App._share_up
        _shared_rig = app.App._shared_rig
        _ptt_shared = staticmethod(app.App._ptt_shared)
        _wait_rig_free = app.App._wait_rig_free
        stop_tx = threading.Event()

        def ui(self, fn, *a):
            fn(*a)

        def log(self, m):
            logs.append(m)
    return Stub(), logs


class Partage(unittest.TestCase):
    CFG = {"rig": "kenwood", "port": "COM3", "ptt": "DTR", "ptt_port": ""}

    def test_passe_par_txpix(self):
        st = {"t": "0"}
        a, logs = _stub()
        a.TX_SHARE = ("127.0.0.1", _serve(st))
        r = a._shared_rig(self.CFG)
        self.assertIsInstance(r, radio.RigctlRig)
        self.assertTrue(r.shared_tx)
        self.assertIn("TxPix", logs[-1])
        self.assertEqual(a._ptt_shared(self.CFG, r)["ptt"], "CAT")          # port COM fermé à HFImage
        self.assertEqual(a._ptt_shared(dict(self.CFG, ptt_port="COM7"), r)["ptt"], "DTR")
        self.assertTrue(a._wait_rig_free(r))

    def test_pas_de_txpix(self):
        a, logs = _stub()
        s = socket.socket()
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
        s.close()                                                            # port fermé : personne
        a.TX_SHARE = ("127.0.0.1", port)
        self.assertIsNone(a._shared_rig(self.CFG))

    def test_attend_fin_emission(self):
        st = {"t": "1"}
        a, logs = _stub()
        a.TX_SHARE = ("127.0.0.1", _serve(st))
        r = a._shared_rig(self.CFG)
        threading.Timer(1.5, lambda: st.__setitem__("t", "0")).start()
        self.assertTrue(a._wait_rig_free(r))
        self.assertTrue(any("(TxPix" in m for m in logs))             # attente annoncée (toute langue)

    def test_rig_open_repli(self):
        try:
            import app
        except (ImportError, OSError) as e:
            self.skipTest(str(e))
        st = {"t": "0"}
        a, logs = _stub()
        a.TX_SHARE = ("127.0.0.1", _serve(st))
        a.rig_lock, a.rig, a.radio_cfg = threading.RLock(), None, dict(self.CFG)
        a._rig_close = lambda: None
        a._sm_reset = lambda: None
        with mock.patch.object(radio, "make_rig", side_effect=RuntimeError("port COM3 occupé")):
            r = app.App._rig_open(a)
        self.assertTrue(getattr(r, "shared_tx", False))
