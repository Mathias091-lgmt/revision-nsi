from outils import *


def test_C7():
    verifier_retour("C7", "mode", [
        (([12, 15, 13, 15, 14, 12, 15, 13],), 15, 'pour chaque élément, combien de fois apparaît-il ? Où remets-tu ce compteur à 0 ?'),
        (([8],), 8, 'pour chaque élément, combien de fois apparaît-il ? Où remets-tu ce compteur à 0 ?'),
        (([1, 2, 2],), 2, 'pour chaque élément, combien de fois apparaît-il ? Où remets-tu ce compteur à 0 ?'),
        (([4, 9, 9, 4],), 4, "en cas d'égalité, on garde le premier : > ou >= ?"),
        (([-1, -1, 5],), -1, 'pour chaque élément, combien de fois apparaît-il ? Où remets-tu ce compteur à 0 ?'),
    ])
