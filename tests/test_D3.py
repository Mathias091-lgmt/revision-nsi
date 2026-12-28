from outils import *


def test_D3():
    verifier_retour("D3", "categorie", [
        ((3,), 'Enfant', '« moins de 12 » : 12 est-il compris ?'),
        ((18,), 'Adulte', '« moins de 12 » : 12 est-il compris ?'),
        ((0,), 'Bébé', '« moins de 12 » : 12 est-il compris ?'),
        ((2,), 'Bébé', '« moins de 12 » : 12 est-il compris ?'),
        ((11,), 'Enfant', '« moins de 12 » : 12 est-il compris ?'),
        ((12,), 'Adolescent', '« moins de 12 » : 12 est-il compris ?'),
        ((17,), 'Adolescent', '« moins de 12 » : 12 est-il compris ?'),
        ((60,), 'Adulte', '« moins de 12 » : 12 est-il compris ?'),
    ])
