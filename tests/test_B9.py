from outils import *


def test_B9():
    verifier_retour("B9", "analyser", [
        (('Bonjour 2026 !',), (7, 4, 2, 1), 'combien de compteurs faut-il ? Tes tests sont-ils bien liés par elif, avec un else à la fin ?'),
        (('',), (0, 0, 0, 0), 'combien de compteurs faut-il ? Tes tests sont-ils bien liés par elif, avec un else à la fin ?'),
        (('?',), (0, 0, 0, 1), 'combien de compteurs faut-il ? Tes tests sont-ils bien liés par elif, avec un else à la fin ?'),
        (('ABC abc',), (6, 0, 1, 0), 'les majuscules sont aussi des lettres.'),
        (('3,14',), (0, 3, 0, 1), 'combien de compteurs faut-il ? Tes tests sont-ils bien liés par elif, avec un else à la fin ?'),
    ])
