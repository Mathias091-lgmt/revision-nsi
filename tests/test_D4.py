from outils import *


def test_D4():
    interdit("D4", "max", "sort", "sorted")
    verifier_retour("D4", "maximum", [
        (([3, 9, 2],), 9, 'quand le champion change-t-il ?'),
        (([5],), 5, 'quand le champion change-t-il ?'),
        (([-7, -2, -9],), -2, 'tous les nombres sont négatifs : par quelle valeur commence ton champion ?'),
        (([1, 2, 3],), 3, 'ton return est-il dans la boucle ?'),
        (([9, 1],), 9, 'quand le champion change-t-il ?'),
    ])
