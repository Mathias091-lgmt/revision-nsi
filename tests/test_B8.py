from outils import *


def test_B8():
    verifier_retour("B8", "alterner", [
        (('python',), 'PyThOn', 'est-ce la lettre ou sa POSITION qui décide ? Quel modèle donne la position ?'),
        (('',), '', 'est-ce la lettre ou sa POSITION qui décide ? Quel modèle donne la position ?'),
        (('a',), 'A', 'est-ce la lettre ou sa POSITION qui décide ? Quel modèle donne la position ?'),
        (('aaaa',), 'AaAa', 'la même lettre peut être en majuscule puis en minuscule : regarde sa position.'),
    ])
