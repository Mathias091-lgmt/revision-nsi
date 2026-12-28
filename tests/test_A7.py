from outils import *


def test_A7():
    verifier_affichage("A7", "triangle", [
        ((3,), ['*', '**', '***'], "au tour i, combien d'étoiles ? Compare avec i pour i = 0."),
        ((1,), ['*'], "au tour i, combien d'étoiles ? Compare avec i pour i = 0."),
        ((0,), [], 'avec n = 0, il ne faut rien afficher.'),
        ((6,), ['*', '**', '***', '****', '*****', '******'], 'ton programme marche-t-il pour toutes les valeurs de n ? (erreur n° 6)'),
    ])
