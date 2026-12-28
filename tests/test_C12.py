from outils import *


def test_C12():
    interdit("C12", "sort", "sorted")
    verifier_retour("C12", "trier", [
        (([25, -3, 12, 15, -42, 17, -36, -25],), [-42, -36, -25, -3, 12, 15, 17, 25], 'as-tu déjà écrit une fonction qui range UN nombre à sa place dans une liste triée ?'),
        (([],), [], 'liste vide : que renvoies-tu ?'),
        (([5],), [5], 'as-tu déjà écrit une fonction qui range UN nombre à sa place dans une liste triée ?'),
        (([2, 1, 2, 1],), [1, 1, 2, 2], 'as-tu perdu des éléments quand il y a des doublons ?'),
        (([3, 2, 1],), [1, 2, 3], 'as-tu déjà écrit une fonction qui range UN nombre à sa place dans une liste triée ?'),
    ])
