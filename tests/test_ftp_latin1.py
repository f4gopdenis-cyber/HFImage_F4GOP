"""2.93 (F5PEY) : « Site web : envoi impossible ('utf-8' codec can't decode byte 0xe9 …) » :
un fichier au nom accentué en Latin-1 dans le dossier du site bloquait la liste (NLST)."""
import ftplib
import os
import socket
import sys
import threading
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import hybrid  # noqa: E402
import websync  # noqa: E402

LISTE = "image1\r\nimage2\r\nphoto_\xe9t\xe9.jpg\r\nhfimage.html\r\n".encode("latin-1")


class Ftp(ftplib.FTP):
    """Vrai ftplib.FTP (décodage de la liste compris), sans réseau."""

    def __init__(self):
        super().__init__()
        self.cmds = []

    def sendcmd(self, c):
        return "200 ok"

    def voidcmd(self, c):
        self.cmds.append(c)
        return "200 ok"

    def voidresp(self):
        return "226 ok"

    def transfercmd(self, c, rest=None):
        a, b = socket.socketpair()

        def envoie():
            a.sendall(LISTE)
            a.close()
        threading.Thread(target=envoie, daemon=True).start()
        return b

    def delete(self, n):
        self.cmds.append(("DELE", n))

    def rename(self, a, b):
        self.cmds.append(("REN", a, b))


class Latin1(unittest.TestCase):
    def test_sans_correction_utf8_echoue(self):
        with self.assertRaises(UnicodeDecodeError):
            Ftp().nlst()

    def test_liste_latin1(self):
        ftp = Ftp()
        self.assertIn("photo_été.jpg", hybrid._nlst(ftp))
        self.assertEqual(ftp.encoding, "utf-8")          # remis comme avant

    def test_rotation_avec_nom_accentue(self):
        ftp = Ftp()
        websync.WebSync._rotate(ftp, "image", 20)
        self.assertEqual(ftp.cmds, [("REN", "image2", "image3"), ("REN", "image1", "image2")])


if __name__ == "__main__":
    unittest.main()
