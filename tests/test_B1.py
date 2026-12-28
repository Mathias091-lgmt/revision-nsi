from outils import *


def test_B1():
    verifier_retour("B1", "nb_voyelles", [
        (('bonjour',), 3, 'ta condition teste-t-elle vraiment chaque voyelle ? (erreur n° 1)'),
        (('',), 0, 'chaîne vide : que renvoies-tu si la boucle ne fait aucun tour ?'),
        (('grr',), 0, 'ta condition teste-t-elle vraiment chaque voyelle ? (erreur n° 1)'),
        (('a',), 1, 'ta condition teste-t-elle vraiment chaque voyelle ? (erreur n° 1)'),
        (('oiseau',), 5, 'ta condition teste-t-elle vraiment chaque voyelle ? (erreur n° 1)'),
    ])
