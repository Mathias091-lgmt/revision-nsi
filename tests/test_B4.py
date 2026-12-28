from outils import *


def test_B4():
    verifier_retour("B4", "tirets", [
        (('NSI',), 'N-S-I-', "ta sortie garde-t-elle ce qu'elle contenait déjà ? (erreur n° 2)"),
        (('',), '', "ta sortie garde-t-elle ce qu'elle contenait déjà ? (erreur n° 2)"),
        (('A',), 'A-', "ta sortie garde-t-elle ce qu'elle contenait déjà ? (erreur n° 2)"),
        (('AA',), 'A-A-', "ta sortie garde-t-elle ce qu'elle contenait déjà ? (erreur n° 2)"),
    ])
