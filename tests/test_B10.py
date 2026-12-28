from outils import *


def test_B10():
    verifier_retour("B10", "compresser", [
        (('aaabbccccdaa',), 'a3b2c4d1a2', "que se passe-t-il quand la lettre change ? Et pour le DERNIER groupe, qui l'ajoute à la sortie ?"),
        (('',), '', 'chaîne vide : mot[0] existe-t-il ?'),
        (('a',), 'a1', "que se passe-t-il quand la lettre change ? Et pour le DERNIER groupe, qui l'ajoute à la sortie ?"),
        (('abc',), 'a1b1c1', "que se passe-t-il quand la lettre change ? Et pour le DERNIER groupe, qui l'ajoute à la sortie ?"),
        (('zzzzzzzzzzzz',), 'z12', "que se passe-t-il quand la lettre change ? Et pour le DERNIER groupe, qui l'ajoute à la sortie ?"),
    ])
