from outils import *


def test_C6():
    verifier_retour("C6", "moyenne_ponderee", [
        (([12.5, 13.6, 18.4, 9.7], [2, 3, 5, 4]), 14.042857143, 'par quoi divises-tu : le nombre de notes ou le total des coefficients ?'),
        (([15], [3]), 15.0, 'par quoi divises-tu : le nombre de notes ou le total des coefficients ?'),
        (([10, 20], [1, 1]), 15.0, 'par quoi divises-tu : le nombre de notes ou le total des coefficients ?'),
        (([10, 20], [1, 3]), 17.5, 'par quoi divises-tu : le nombre de notes ou le total des coefficients ?'),
    ], approx=True)
