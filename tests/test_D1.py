from outils import *


def test_D1():
    verifier_retour("D1", "carre", [
        ((-3,), 9, "le carré d'un nombre négatif est positif."),
        ((0,), 0, 'quelle opération donne le carré ?'),
        ((5,), 25, 'quelle opération donne le carré ?'),
    ])
    verifier_retour("D1", "aire_rectangle", [
        ((4, 5), 20, 'aire ou périmètre ?'),
        ((0, 7), 0, 'aire ou périmètre ?'),
        ((2.5, 2), 5.0, 'aire ou périmètre ?'),
    ])
