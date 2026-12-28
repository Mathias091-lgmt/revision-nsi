from outils import *


def test_A3():
    verifier_retour("A3", "cinema", [
        ((15, 16), '8 € chacun', 'ta condition compare-t-elle bien CHAQUE âge à 18 ? (erreur n° 1)'),
        ((15, 30), '17 €', 'ta condition compare-t-elle bien CHAQUE âge à 18 ? (erreur n° 1)'),
        ((30, 15), '17 €', "et si c'est la deuxième personne qui est mineure ?"),
        ((30, 40), '20 €', 'ta condition compare-t-elle bien CHAQUE âge à 18 ? (erreur n° 1)'),
        ((18, 18), '20 €', 'à 18 ans pile, est-on mineur ?'),
        ((17, 18), '17 €', 'à 18 ans pile, est-on mineur ?'),
    ])
