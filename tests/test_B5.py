from outils import *


def test_B5():
    verifier_retour("B5", "plus_croissants", [
        (('TOTO',), 'T+O++T+++O++++', "combien de + après la lettre d'indice 0 ? d'indice 1 ? As-tu mis des parenthèses ? (erreur n° 4)"),
        (('',), '', "combien de + après la lettre d'indice 0 ? d'indice 1 ? As-tu mis des parenthèses ? (erreur n° 4)"),
        (('A',), 'A+', "combien de + après la lettre d'indice 0 ? d'indice 1 ? As-tu mis des parenthèses ? (erreur n° 4)"),
        (('NSI',), 'N+S++I+++', "combien de + après la lettre d'indice 0 ? d'indice 1 ? As-tu mis des parenthèses ? (erreur n° 4)"),
    ])
