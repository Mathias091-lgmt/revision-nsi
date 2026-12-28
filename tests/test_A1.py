from outils import *


def test_A1():
    verifier_retour("A1", "pair_ou_impair", [
        ((7,), 'impair', 'que vaut le reste de la division de n par 2 ?'),
        ((8,), 'pair', 'que vaut le reste de la division de n par 2 ?'),
        ((0,), 'pair', 'et 0, quel est son reste dans la division par 2 ?'),
        ((-3,), 'impair', 'que vaut le reste de la division de n par 2 ?'),
    ])
