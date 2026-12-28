from outils import *


def test_D6():
    verifier_retour("D6", "tous_positifs", [
        (([3, -1],), False, 'question « tous ? » : un seul contre-exemple suffit. Où places-tu chaque return ?'),
        (([3, 1, 7],), True, 'question « tous ? » : un seul contre-exemple suffit. Où places-tu chaque return ?'),
        (([-1, 3],), False, 'question « tous ? » : un seul contre-exemple suffit. Où places-tu chaque return ?'),
        (([],), True, 'liste vide : y a-t-il un contre-exemple ?'),
        (([0],), True, 'ici, 0 compte comme positif.'),
        (([-4],), False, 'question « tous ? » : un seul contre-exemple suffit. Où places-tu chaque return ?'),
    ])
