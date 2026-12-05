"""Tests des analyses complémentaires de R1 (#195) : python -m unittest test_analyse_r1_complements (depuis scripts/evaluation)."""

import unittest

from analyse_r1_complements import auc, mots, phrases, simuler_seuil


class TestMots(unittest.TestCase):
    def test_reference_finale_et_ponctuation_ne_comptent_pas(self):
        self.assertEqual(mots("Chaque mois ouvre droit à 2,5 jours [P2]."), 7)

    def test_plusieurs_references(self):
        self.assertEqual(mots("Une fois [P1][P3], si un accord le prévoit [P1]."), 7)

    def test_phrases(self):
        self.assertEqual(phrases("Première phrase [P1]. Seconde phrase [P2]."), 2)


class TestAuc(unittest.TestCase):
    def test_separation_parfaite(self):
        self.assertEqual(auc([0.9, 0.8], [0.7, 0.6]), 1.0)

    def test_egalites_pour_moitie(self):
        self.assertEqual(auc([0.8], [0.8]), 0.5)

    def test_population_vide_refusee(self):
        with self.assertRaises(Exception):
            auc([], [0.5])


class TestSeuil(unittest.TestCase):
    def ligne(self, score, classe="reponse_citee"):
        return {"id": "V", "score_max": score, "classe": classe, "passages_cites": ["p1"], "citations": ["[P1]"],
                "reponse": "texte [P1]."}

    def test_strictement_sous_le_seuil_devient_abstention(self):
        [l] = simuler_seuil([self.ligne(0.85)], 0.86)
        self.assertEqual((l["classe"], l["passages_cites"], l["sous_le_seuil_simule"]), ("abstention", [], True))

    def test_egal_au_seuil_inchange(self):
        [l] = simuler_seuil([self.ligne(0.86)], 0.86)
        self.assertEqual((l["classe"], l["passages_cites"], l["sous_le_seuil_simule"]), ("reponse_citee", ["p1"], False))

    def test_erreur_technique_sous_le_seuil_devient_abstention(self):
        [l] = simuler_seuil([self.ligne(0.80, "erreur_technique")], 0.86)
        self.assertEqual(l["classe"], "abstention")


if __name__ == "__main__":
    unittest.main()
