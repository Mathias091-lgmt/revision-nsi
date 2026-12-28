from outils import *


def test_A4():
    verifier_affichage("A4", "table", [
        ((7,), ['7 x 1 = 7', '7 x 2 = 14', '7 x 3 = 21', '7 x 4 = 28', '7 x 5 = 35', '7 x 6 = 42', '7 x 7 = 49', '7 x 8 = 56', '7 x 9 = 63', '7 x 10 = 70'], "combien de lignes faut-il ? Par quel nombre commence range, et où s'arrête-t-il ?"),
        ((1,), ['1 x 1 = 1', '1 x 2 = 2', '1 x 3 = 3', '1 x 4 = 4', '1 x 5 = 5', '1 x 6 = 6', '1 x 7 = 7', '1 x 8 = 8', '1 x 9 = 9', '1 x 10 = 10'], "combien de lignes faut-il ? Par quel nombre commence range, et où s'arrête-t-il ?"),
        ((0,), ['0 x 1 = 0', '0 x 2 = 0', '0 x 3 = 0', '0 x 4 = 0', '0 x 5 = 0', '0 x 6 = 0', '0 x 7 = 0', '0 x 8 = 0', '0 x 9 = 0', '0 x 10 = 0'], "combien de lignes faut-il ? Par quel nombre commence range, et où s'arrête-t-il ?"),
    ])
