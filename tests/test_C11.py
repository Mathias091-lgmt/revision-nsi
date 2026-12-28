from outils import *


def test_C11():
    verifier_retour("C11", "n_premiers", [
        ((5, [1, 2, 3, 4]), [1, 2, 3, 4], 'que se passe-t-il si n est plus grand que la longueur de la liste ?'),
        ((2, [1, 2, 3, 4]), [1, 2], 'que se passe-t-il si n est plus grand que la longueur de la liste ?'),
        ((4, [1, 2, 3, 4]), [1, 2, 3, 4], 'que se passe-t-il si n est plus grand que la longueur de la liste ?'),
        ((0, [1, 2]), [], 'n = 0 : la liste renvoyée est vide.'),
        ((3, []), [], 'que se passe-t-il si n est plus grand que la longueur de la liste ?'),
        ((1, [9]), [9], 'que se passe-t-il si n est plus grand que la longueur de la liste ?'),
    ])
