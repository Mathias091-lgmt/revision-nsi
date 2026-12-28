from outils import *


def test_D7():
    verifier_retour("D7", "division", [
        ((17, 5), (3, 2), 'quel opérateur donne le quotient ? Lequel donne le reste ?'),
        ((10, 5), (2, 0), 'quel opérateur donne le quotient ? Lequel donne le reste ?'),
        ((3, 7), (0, 3), 'quel opérateur donne le quotient ? Lequel donne le reste ?'),
        ((0, 4), (0, 0), 'quel opérateur donne le quotient ? Lequel donne le reste ?'),
    ])
