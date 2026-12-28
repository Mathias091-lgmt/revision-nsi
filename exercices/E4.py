"""E4 - Compléter un programme

Remplace les quatre ... pour colorier un rectangle de 3 COLONNES et 4 LIGNES,
avec un coin en haut à gauche de l'image.

Pour voir ton image, enlève les # des deux dernières lignes,
puis lance depuis le dossier principal : python exercices/E4.py
Corrigé (après) : corriges/E.md

Vérifier : python verifier.py E4
"""

import sys

sys.path.append(".")  # permet de trouver pixel_art.py, ne pas modifier
from pixel_art import *


def rectangle():
    creer_image(5, 5)
    for x in range(...):
        for y in range(...):
            colorier(..., ...)


# rectangle()
# afficher_image()
