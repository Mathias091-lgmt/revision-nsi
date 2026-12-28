from outils import *


def test_C5():
    verifier_retour("C5", "fusion", [
        (([13, 15, 12, 17, 15], [18, 15, 14, 13, 19, 20]), [13, 15, 12, 17, 18, 14, 19, 20], "combien de listes faut-il parcourir ? Où cherches-tu si l'élément est déjà présent ?"),
        (([], []), [], "combien de listes faut-il parcourir ? Où cherches-tu si l'élément est déjà présent ?"),
        (([], [1, 1]), [1], "combien de listes faut-il parcourir ? Où cherches-tu si l'élément est déjà présent ?"),
        (([2], []), [2], "combien de listes faut-il parcourir ? Où cherches-tu si l'élément est déjà présent ?"),
        (([4, 4], [4]), [4], "combien de listes faut-il parcourir ? Où cherches-tu si l'élément est déjà présent ?"),
    ])
