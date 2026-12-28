from outils import *


def test_A9():
    verifier_retour("A9", "nb_divisions", [
        ((20,), 4, "déroule n = 20 dans un tableau : n, compteur. Quand t'arrêtes-tu ?"),
        ((1,), 0, 'si n vaut déjà 1, combien de divisions ?'),
        ((2,), 1, "déroule n = 20 dans un tableau : n, compteur. Quand t'arrêtes-tu ?"),
        ((1000,), 9, "déroule n = 20 dans un tableau : n, compteur. Quand t'arrêtes-tu ?"),
    ])
