from outils import *


def test_C4():
    interdit("C4", "sort", "sorted")
    verifier_retour("C4", "inserer", [
        ((12, [2, 4, 8, 10, 15, 19, 20, 25]), [2, 4, 8, 10, 12, 15, 19, 20, 25], "à quelle position s'arrêtent les nombres plus petits que x ?"),
        ((5, []), [5], 'liste vide : x doit quand même être ajouté.'),
        ((1, [2, 3]), [1, 2, 3], 'et si x est plus petit que tous les autres ?'),
        ((9, [2, 3]), [2, 3, 9], 'et si x est plus grand que tous les autres ?'),
        ((3, [1, 3, 5]), [1, 3, 3, 5], "x peut déjà être présent ; il ne doit être ajouté qu'une seule fois."),
        ((1, [4]), [1, 4], "à quelle position s'arrêtent les nombres plus petits que x ?"),
    ])
