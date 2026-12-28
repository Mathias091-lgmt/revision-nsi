from outils import *


def test_C13():
    import ast

    verifier_retour("C13", "somme_tuple", [
        (((5, 8, 6),), 19, "combien de variables à gauche du = ?"),
        (((0, 0, 0),), 0, "combien de variables à gauche du = ?"),
        (((-1, 2, 10),), 11, "combien de variables à gauche du = ?"),
    ])
    if not any(isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Tuple) for n in ast.walk(arbre("C13"))):
        echec("Le résultat est bon, mais l'énoncé demande un dépaquetage : plusieurs variables à gauche du =.")
    if len(str(charger("C13").explication).split()) < 4:
        echec("Question 1 réussie. Il reste la question 2 : écris ta phrase dans explication.")
