from outils import *


def test_A10():
    verifier_affichage("A10", "pyramide", [
        ((4,), ['   *', '  ***', ' *****', '*******'], "ligne 1 : combien d'espaces, puis combien d'étoiles ? Colles-tu les deux morceaux avec + ?"),
        ((1,), ['*'], "avec n = 1, il n'y a aucun espace et une seule étoile."),
        ((0,), [], 'avec n = 0, il ne faut rien afficher.'),
        ((6,), ['     *', '    ***', '   *****', '  *******', ' *********', '***********'], 'ton programme marche-t-il pour toutes les valeurs de n ? (erreur n° 6)'),
    ])
