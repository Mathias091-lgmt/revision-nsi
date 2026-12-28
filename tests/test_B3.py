from outils import *


def test_B3():
    interdit("B3", "replace")
    verifier_retour("B3", "masquer", [
        (('banane',), 'b*n*ne', "que faut-il ajouter à la sortie quand la lettre n'est PAS un a ?"),
        (('',), '', "que faut-il ajouter à la sortie quand la lettre n'est PAS un a ?"),
        (('a',), '*', "que faut-il ajouter à la sortie quand la lettre n'est PAS un a ?"),
        (('nsi',), 'nsi', "que faut-il ajouter à la sortie quand la lettre n'est PAS un a ?"),
        (('aaa',), '***', "que faut-il ajouter à la sortie quand la lettre n'est PAS un a ?"),
    ])
