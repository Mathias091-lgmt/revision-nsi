"""E2 - Numéroter les cases (2)

À faire d'abord sur papier, avec un tableau de trace, sans lancer le programme.

    creer_image(5, 5)
    for i in range(5):
        if i < 3:
            colorier(i, i)
        else:
            colorier(3, i)

Numérote les cases dans l'ordre où elles sont coloriées, puis recopie ta grille ci-dessous.
Corrigé (après) : corriges/E.md

Vérifier : python verifier.py E2
"""

# grille[y][x] : une ligne de texte = une ligne de l'image, la ligne 0 est en haut.
# Remplace les 0 des cases coloriées par leur numéro d'ordre (1, 2, 3...).
#    x = 0  1  2  3  4
grille = [
        [0, 0, 0, 0, 0],  # y = 0
        [0, 0, 0, 0, 0],  # y = 1
        [0, 0, 0, 0, 0],  # y = 2
        [0, 0, 0, 0, 0],  # y = 3
        [0, 0, 0, 0, 0],  # y = 4
]
