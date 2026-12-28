from outils import *


def test_C2():
    verifier_retour("C2", "negatifs_positifs", [
        (([1, -5, 2, -3],), [-5, -3, 1, 2], 'dans quelle liste range-t-on chaque nombre ? Dans quel ordre assembles-tu Lneg et Lpos ?'),
        (([],), [], 'dans quelle liste range-t-on chaque nombre ? Dans quel ordre assembles-tu Lneg et Lpos ?'),
        (([4],), [4], 'dans quelle liste range-t-on chaque nombre ? Dans quel ordre assembles-tu Lneg et Lpos ?'),
        (([-1, -2],), [-1, -2], 'dans quelle liste range-t-on chaque nombre ? Dans quel ordre assembles-tu Lneg et Lpos ?'),
        (([0, -1, 3],), [-1, 0, 3], 'le 0 va avec les positifs.'),
    ])
