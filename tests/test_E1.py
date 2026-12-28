from outils import *


def test_E1():
    verifier_grille("E1", [
        [0, 0, 0, 0, 1],
        [0, 0, 0, 0, 0],
        [0, 0, 0, 2, 0],
        [0, 0, 0, 0, 0],
        [0, 0, 3, 0, 0],
    ])
