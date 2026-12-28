from outils import *


def test_D9():
    verifier_retour("D9", "moyenne", [
        (([2, 4, 6],), 4.0, 'total divisé par quoi ? / ou // ? Ton return est-il après la boucle ?'),
        (([5],), 5.0, 'total divisé par quoi ? / ou // ? Ton return est-il après la boucle ?'),
        (([1, 2],), 1.5, 'total divisé par quoi ? / ou // ? Ton return est-il après la boucle ?'),
        (([-3, 3],), 0.0, 'total divisé par quoi ? / ou // ? Ton return est-il après la boucle ?'),
    ], approx=True)
