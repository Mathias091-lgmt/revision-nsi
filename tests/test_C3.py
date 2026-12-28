from outils import *


def test_C3():
    verifier_retour("C3", "sans_doublons", [
        (([1, 2, 5, 8, 6, 2, 5, 9, 1, 8, 8],), [1, 2, 5, 8, 6, 9], 'dans quelle liste dois-tu chercher si x est déjà présent : L ou la sortie ?'),
        (([],), [], 'dans quelle liste dois-tu chercher si x est déjà présent : L ou la sortie ?'),
        (([7],), [7], 'dans quelle liste dois-tu chercher si x est déjà présent : L ou la sortie ?'),
        (([3, 3, 3],), [3], 'dans quelle liste dois-tu chercher si x est déjà présent : L ou la sortie ?'),
    ])
