"""2.85 (F4GOP) : dépôt FTP plus rapide (fin FTPS bornée, rotation du site sans commandes inutiles)."""
import io
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import hybrid  # noqa: E402
import websync  # noqa: E402


class Conn:
    def __init__(self):
        self.sent, self.timeout = b"", None

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False

    def sendall(self, b):
        self.sent += b

    def settimeout(self, t):
        self.timeout = t

    def unwrap(self):
        raise TimeoutError("le serveur ne ferme jamais le TLS")


class Ftp:
    def __init__(self, names=()):
        self.names, self.cmds, self.conn = list(names), [], Conn()

    def voidcmd(self, c):
        self.cmds.append(c)

    def transfercmd(self, c):
        self.cmds.append(c)
        return self.conn

    def voidresp(self):
        return "226 ok"

    def nlst(self):
        return list(self.names)

    def delete(self, n):
        self.cmds.append(("DELE", n))

    def rename(self, a, b):
        self.cmds.append(("REN", a, b))


class Rapide(unittest.TestCase):
    def test_fin_ftps_bornee(self):
        ftp, calls = Ftp(), []
        data = os.urandom(300_000)
        self.assertEqual(hybrid._stor(ftp, "STOR x", io.BytesIO(data), callback=calls.append), "226 ok")
        self.assertEqual(ftp.conn.sent, data)
        self.assertEqual(ftp.conn.timeout, hybrid.TLS_CLOSE_WAIT)
        self.assertEqual(len(calls), -(-len(data) // hybrid.BLOCK))      # blocs de 64 ko

    def test_rotation_seulement_les_presentes(self):
        ftp = Ftp(["image1", "image2", "hfimage.html"])
        websync.WebSync._rotate(ftp, "image", 20)
        self.assertEqual(ftp.cmds, [("REN", "image2", "image3"), ("REN", "image1", "image2")])

    def test_rotation_site_plein(self):
        ftp = Ftp([websync.remote("TX", i) for i in range(1, 6)])
        websync.WebSync._rotate(ftp, "TX", 5)
        self.assertEqual(ftp.cmds[0], ("DELE", "TX5.jpg"))
        self.assertEqual(len(ftp.cmds), 5)


class Decalage(unittest.TestCase):
    """2.91 : « 503 RNFR required first » (qsl.net) : délai dépassé pendant le décalage des images."""

    def test_delai_depasse_nouvelle_connexion(self):
        import tempfile
        from unittest import mock
        from PIL import Image

        class Lent(Ftp):
            def rename(self, a, b):
                raise TimeoutError("timed out")

            def cwd(self, d):
                pass

            def storbinary(self, cmd, f, *a, **k):
                self.cmds.append(cmd)

            def quit(self):
                pass

        first, fresh = Lent(["image1", "image2"]), Ftp()
        fresh.cwd = lambda d: None
        fresh.storbinary = lambda cmd, f, *a, **k: fresh.cmds.append(cmd)
        fresh.quit = lambda: None
        conns = iter([first, fresh])
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "i.png")
            Image.new("RGB", (40, 30)).save(p)
            logs = []
            w = websync.WebSync(os.path.join(d, "s.json"), log=logs.append)
            with mock.patch.object(websync.hybrid, "_ftp_connect", lambda cfg, timeout=20: next(conns)):
                w._do("img", {"count": 20, "call": "F4GOP"}, "rx", p, "F4GOP test")
        self.assertIn("STOR image1", fresh.cmds)                   # image envoyée sur la connexion neuve
        self.assertTrue(any("nouvelle connexion" in m for m in logs))
        self.assertIn("mise en ligne", logs[-1])


if __name__ == "__main__":
    unittest.main()
