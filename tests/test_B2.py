from outils import *


def test_B2():
    verifier_retour("B2", "inverser", [
        (('python',), 'nohtyp', 'à chaque tour, places-tu la nouvelle lettre avant ou après ce que tu as déjà ?'),
        (('',), '', 'chaîne vide : que vaut ta sortie avant la boucle ?'),
        (('a',), 'a', 'à chaque tour, places-tu la nouvelle lettre avant ou après ce que tu as déjà ?'),
        (('ab',), 'ba', 'à chaque tour, places-tu la nouvelle lettre avant ou après ce que tu as déjà ?'),
    ])
