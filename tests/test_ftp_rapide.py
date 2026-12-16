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


if __name__ == "__main__":
    unittest.main()
