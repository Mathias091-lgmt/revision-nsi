from outils import *


def test_A5():
    verifier_retour("A5", "somme", [
        ((10,), 55, 'que vaut ton total avant la boucle ? Le dernier nombre n est-il compté ?'),
        ((1,), 1, 'que vaut ton total avant la boucle ? Le dernier nombre n est-il compté ?'),
        ((0,), 0, 'si n = 0, la boucle fait combien de tours ? Que renvoies-tu alors ?'),
        ((100,), 5050, 'que vaut ton total avant la boucle ? Le dernier nombre n est-il compté ?'),
    ])
