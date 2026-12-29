"""A2 - Mention d'une note

Écris la fonction mention(note) qui renvoie :
    "TB" à partir de 16, "B" à partir de 14, "AB" à partir de 12,
    "P" à partir de 10, "ajourné" en dessous de 10.

Exemples : mention(15) renvoie "B"
           mention(9.5) renvoie "ajourné"

Vérifier : python verifier.py A2
"""

def mention(note):
    if note >= 16:
        return "TB"
    elif note >= 14:
        return "B"
    elif note >= 12:
        return "AB"
    elif note >= 10:
        return "P"
    else:
        return "ajourné"
