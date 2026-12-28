from outils import *


def test_C8():
    verifier_retour("C8", "indice_max", [
        (([2, 3, 3, 1],), 1, 'la position demandée est la première : > ou >= ?'),
        (([7],), 0, 'renvoies-tu la valeur ou sa position ?'),
        (([1, 2, 9],), 2, 'renvoies-tu la valeur ou sa position ?'),
        (([-5, -2, -9],), 1, "avec des nombres négatifs, d'où part ton champion ?"),
        (([9, 1, 2],), 0, 'renvoies-tu la valeur ou sa position ?'),
    ])
