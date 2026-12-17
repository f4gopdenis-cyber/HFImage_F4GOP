"""2.89 (F4GOP) : connexion FTP ouverte d'avance et gardée pour l'image suivante."""
import os
import sys
import time
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import hybrid  # noqa: E402

CFG = {"host": "ftp.example.org", "port": 21, "user": "u", "password": "p", "dir": "img",
       "url": "https://example.org/img/"}


class Ftp:
    opened = 0

    def __init__(self):
        Ftp.opened += 1
        self.stored, self.dead = [], False

    def voidcmd(self, c):
        if self.dead:
            raise EOFError

    def cwd(self, d):
        pass

    def storbinary(self, cmd, f, *a, **k):
        self.stored.append(cmd)

    def nlst(self):
        return []

    def quit(self):
        pass

    def close(self):
        pass


class Pret(unittest.TestCase):
    def setUp(self):
        hybrid.close_all()
        Ftp.opened = 0
        self.p = mock.patch.object(hybrid, "_ftp_connect", lambda cfg, timeout=20: Ftp())
        self.p.start()

    def tearDown(self):
        self.p.stop()
        hybrid.close_all()

    def test_ouverte_d_avance_puis_reutilisee(self):
        hybrid.warm_up(CFG, CFG["dir"]).join(2)
        self.assertEqual(Ftp.opened, 1)
        hybrid.upload(CFG, "A.jpg", b"x" * 1000)
        hybrid.upload(CFG, "B.jpg", b"y" * 1000)
        self.assertEqual(Ftp.opened, 1)                    # une seule session pour deux images

    def test_connexion_coupee(self):
        hybrid.warm_up(CFG, CFG["dir"]).join(2)
        with hybrid._cv:
            next(iter(hybrid._pool.values()))[0].dead = True
        hybrid.upload(CFG, "A.jpg", b"x" * 1000)
        self.assertEqual(Ftp.opened, 2)                    # coupée : nouvelle connexion, envoi réussi

    def test_autre_serveur(self):
        hybrid.warm_up(CFG, CFG["dir"]).join(2)
        hybrid.upload(dict(CFG, host="ftp.autre.org"), "A.jpg", b"x")
        self.assertEqual(Ftp.opened, 2)

    def test_attend_celle_en_cours(self):
        slow = lambda cfg, timeout=20: (time.sleep(0.3), Ftp())[1]
        with mock.patch.object(hybrid, "_ftp_connect", slow):
            hybrid.warm_up(CFG, CFG["dir"])
            hybrid.upload(CFG, "A.jpg", b"x")
        self.assertEqual(Ftp.opened, 1)


if __name__ == "__main__":
    unittest.main()
