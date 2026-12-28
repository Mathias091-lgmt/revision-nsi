from outils import *


def test_D8():
    verifier_retour("D8", "compter_voyelles", [
        (('BONJOUR',), 3, 'ta fonction reconnaît-elle les majuscules ET les minuscules ?'),
        (('bonjour',), 3, 'ta fonction reconnaît-elle les majuscules ET les minuscules ?'),
        (('Oiseau',), 5, 'ta fonction reconnaît-elle les majuscules ET les minuscules ?'),
        (('',), 0, 'chaîne vide : 0 voyelle.'),
        (('BCD',), 0, 'ta condition compare-t-elle la lettre à chaque voyelle ? (erreur n° 1)'),
    ])
