from outils import *


def test_D5():
    verifier_retour("D5", "contient", [
        (([1, 2, 3], 2), True, 'question « existe-t-il ? » : quand peux-tu répondre True ? Quand peux-tu répondre False ?'),
        (([1, 2, 3], 3), True, 'question « existe-t-il ? » : quand peux-tu répondre True ? Quand peux-tu répondre False ?'),
        (([1, 2, 3], 1), True, 'question « existe-t-il ? » : quand peux-tu répondre True ? Quand peux-tu répondre False ?'),
        (([1, 2, 3], 8), False, 'question « existe-t-il ? » : quand peux-tu répondre True ? Quand peux-tu répondre False ?'),
        (([], 1), False, 'liste vide : x ne peut pas y être.'),
        (([4], 4), True, 'question « existe-t-il ? » : quand peux-tu répondre True ? Quand peux-tu répondre False ?'),
    ])
