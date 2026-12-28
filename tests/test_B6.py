from outils import *


def test_B6():
    verifier_retour("B6", "sans_doublons", [
        (('programmation',), 'progamtin', "avant d'ajouter une lettre, où dois-tu regarder si elle est déjà présente ?"),
        (('',), '', "avant d'ajouter une lettre, où dois-tu regarder si elle est déjà présente ?"),
        (('a',), 'a', "avant d'ajouter une lettre, où dois-tu regarder si elle est déjà présente ?"),
        (('aaaa',), 'a', "avant d'ajouter une lettre, où dois-tu regarder si elle est déjà présente ?"),
        (('nsi',), 'nsi', "avant d'ajouter une lettre, où dois-tu regarder si elle est déjà présente ?"),
    ])
