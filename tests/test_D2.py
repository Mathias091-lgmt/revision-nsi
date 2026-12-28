from outils import *


def test_D2():
    verifier_retour("D2", "est_pair", [
        ((7,), False, 'que vaut le reste de n dans la division par 2 ?'),
        ((8,), True, 'que vaut le reste de n dans la division par 2 ?'),
        ((0,), True, 'que vaut le reste de n dans la division par 2 ?'),
        ((-4,), True, 'que vaut le reste de n dans la division par 2 ?'),
    ])
    exige_une_ligne("D2", "est_pair")
