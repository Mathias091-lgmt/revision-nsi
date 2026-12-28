from outils import *


def test_C10():
    verifier_retour("C10", "sommes", [
        (([[-5, 3, 17], [12, -2, 16, 2], [-34, 11], [-11, 36, -42, 14, 8]],), [15, 28, -23, 5], 'faut-il un seul total, ou un total par liste interne ? Où écris-tu total = 0 ? (erreur n° 12)'),
        (([],), [], 'faut-il un seul total, ou un total par liste interne ? Où écris-tu total = 0 ? (erreur n° 12)'),
        (([[]],), [0], "la somme d'une liste vide vaut 0."),
        (([[4]],), [4], 'faut-il un seul total, ou un total par liste interne ? Où écris-tu total = 0 ? (erreur n° 12)'),
    ])
