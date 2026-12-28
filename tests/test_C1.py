from outils import *


def test_C1():
    verifier_retour("C1", "carres", [
        ((10,), [1, 4, 9, 16, 25, 36, 49, 64, 81, 100], "par quel nombre commence ton range ? Où s'arrête-t-il ?"),
        ((1,), [1], "par quel nombre commence ton range ? Où s'arrête-t-il ?"),
        ((0,), [], "par quel nombre commence ton range ? Où s'arrête-t-il ?"),
    ])
    exige_comprehension("C1", "carres")
