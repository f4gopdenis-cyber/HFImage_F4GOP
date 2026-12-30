"""3.05 (G4OAX) : choisir les reports affichés dans Rx Ok : les nôtres ne sont plus remplacés par ceux
de l'image d'une autre station."""
import json
import unittest

import test_rxok_vide


class Choix(unittest.TestCase):
    setUp, tearDown = test_rxok_vide.RxOk.setUp, test_rxok_vide.RxOk.tearDown

    def choisir(self, val):
        self.a.v_rxok_show.set(val)
        self.a._rxok_choose()

    def lignes(self):
        return [r.split()[0] for r in self.a.lst_rxok.get(0, "end")]

    def titre(self):
        return self.a.lb_rxok.cget("text")

    def emettre_puis_recevoir(self):
        self.a._rxok_reset(1)
        self.a._rxok_add("G4LVD", 3, 1)
        self.a._rxok_show(99)                   # image d'une autre station, avec ses reports
        self.a._rxok_add("DL1GVR", 5, 99)

    def test_depart_comme_avant(self):
        self.emettre_puis_recevoir()
        self.assertEqual((self.lignes(), self.titre()), (["DL1GVR"], "Rx Ok (1) ▾"))

    def test_mes_emissions(self):
        self.choisir("mine")
        self.assertEqual(self.titre(), "Mes Rx Ok (0) ▾")
        self.emettre_puis_recevoir()
        self.assertEqual((self.lignes(), self.titre()), (["G4LVD"], "Mes Rx Ok (1) ▾"))
        self.a._rxok_add("F6CEE", 2, 1)         # report arrivé plus tard : ajouté
        self.assertEqual(self.lignes(), ["F6CEE", "G4LVD"])
        with open(self.app.CONF_PATH) as f:
            self.assertEqual(json.load(f)["rxok_show"], "mine")
        self.choisir("last")
        self.assertEqual(self.lignes(), ["DL1GVR"])

    def test_une_emission_precise(self):
        self.emettre_puis_recevoir()
        self.a._rxok_reset(None)                # hybride : numéro connu plus tard, rien n'est effacé
        self.a._rxok_reset(2)
        self.a._rxok_add("EI7BFB", 1, 2)
        m = self.a.rxok_menu
        self.a._fill_rxok_menu(m)
        labels = [m.entrycget(i, "label") for i in range(m.index("end") + 1) if m.type(i) != "separator"]
        self.assertEqual(len(labels), 4)
        self.assertRegex(labels[2], r"^Mon émission de \d\d:\d\d.* \(1\)$")
        m.invoke(m.index("end"))                # la plus ancienne
        self.assertEqual(self.lignes(), ["G4LVD"])
        self.assertRegex(self.titre(), r"^\d\d:\d\d.* \(1\) ▾$")
        for i in range(100, 200):               # beaucoup d'images et d'émissions ensuite : elle reste
            self.a._rxok_add("ON4AA", 0, i)
            self.a._rxok_show(i)
        for i in range(200, 215):
            self.a._rxok_reset(i)
        self.assertEqual(self.lignes(), ["G4LVD"])
        self.assertEqual(len(self.a.rxok_tx), 11)

    def test_nos_reports_gardes_malgre_le_trafic(self):
        self.a._rxok_reset(1)
        self.a._rxok_add("G4LVD", 3, 1)
        for i in range(100, 200):
            self.a._rxok_add("ON4AA", 0, i)
            self.a._rxok_show(i)
        self.choisir("mine")
        self.assertEqual(self.lignes(), ["G4LVD"])

    def test_anglais(self):
        self.choisir("mine")
        self.a.set_language("en")
        try:
            self.assertEqual(self.titre(), "My Rx Ok (0) ▾")
            self.a._rxok_reset(1)
            self.a._fill_rxok_menu(self.a.rxok_menu)
            self.assertRegex(self.a.rxok_menu.entrycget("end", "label"), r"^My \d\d:\d\d.* transmission \(0\)$")
        finally:
            self.a.set_language("fr")


if __name__ == "__main__":
    unittest.main()
