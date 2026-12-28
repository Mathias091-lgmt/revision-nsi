from outils import *


def test_B7():
    verifier_retour("B7", "est_palindrome", [
        (('radar',), True, 'est-ce une question « tous ? » ou « existe-t-il ? » ? Où placer chaque return ?'),
        (('python',), False, 'est-ce une question « tous ? » ou « existe-t-il ? » ? Où placer chaque return ?'),
        (('',), True, 'chaîne vide : ta fonction doit renvoyer True.'),
        (('a',), True, 'est-ce une question « tous ? » ou « existe-t-il ? » ? Où placer chaque return ?'),
        (('elle',), True, 'essaie avec un nombre pair de lettres.'),
        (('abca',), False, 'tu compares peut-être seulement la première et la dernière lettre.'),
    ])
