from outils import *


def test_A2():
    verifier_retour("A2", "mention", [
        ((15,), 'B', "dans quel ordre fais-tu tes tests ? Le premier test vrai l'emporte."),
        ((9.5,), 'ajourné', "dans quel ordre fais-tu tes tests ? Le premier test vrai l'emporte."),
        ((18,), 'TB', "dans quel ordre fais-tu tes tests ? Le premier test vrai l'emporte."),
        ((16,), 'TB', 'la note limite est comprise : > ou >= ?'),
        ((14,), 'B', 'la note limite est comprise : > ou >= ?'),
        ((12,), 'AB', 'la note limite est comprise : > ou >= ?'),
        ((10,), 'P', 'la note limite est comprise : > ou >= ?'),
        ((13.5,), 'AB', "dans quel ordre fais-tu tes tests ? Le premier test vrai l'emporte."),
        ((0,), 'ajourné', "dans quel ordre fais-tu tes tests ? Le premier test vrai l'emporte."),
    ])
