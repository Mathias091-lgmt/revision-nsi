from outils import *


def test_C9():
    interdit("C9", "sum")
    verifier_retour("C9", "somme_totale", [
        (([[-5, 3, 17], [12, -2, 16, 2], [-34, 11], [-11, 36, -42, 14, 8]],), 25, 'combien de boucles faut-il pour atteindre chaque nombre ? Où est ton return ?'),
        (([],), 0, 'combien de boucles faut-il pour atteindre chaque nombre ? Où est ton return ?'),
        (([[], [3]],), 3, 'une liste interne peut être vide.'),
        (([[4]],), 4, 'combien de boucles faut-il pour atteindre chaque nombre ? Où est ton return ?'),
    ])
