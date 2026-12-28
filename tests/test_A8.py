from outils import *


def test_A8():
    verifier_affichage("A8", "lignes_plus", [
        ((5,), ['+++++', ' +++', '  +'], "fais un tableau : numéro de ligne, nombre d'espaces, nombre de +."),
        ((1,), ['+'], "fais un tableau : numéro de ligne, nombre d'espaces, nombre de +."),
        ((4,), ['++++', ' ++'], "et si n est pair ? Où faut-il s'arrêter ?"),
        ((7,), ['+++++++', ' +++++', '  +++', '   +'], "fais un tableau : numéro de ligne, nombre d'espaces, nombre de +."),
    ])
