"""Version locale minimale de pixel_art, pour s'entraîner sans le module du lycée.

    from pixel_art import *

    creer_image(largeur, hauteur)   crée une image vide
    colorier(x, y)                  colorie une case : x = COLONNE, y = LIGNE
    afficher_image()                affiche la grille en texte

La ligne 0 est EN HAUT. Le nombre affiché dans une case est son numéro
d'ordre : 1 pour la première case coloriée, 2 pour la deuxième, etc.
Une case coloriée deux fois garde son premier numéro.
"""

# Les noms qui commencent par _ ne sont pas importés par « import * ».
_image = {"largeur": 0, "hauteur": 0, "appels": 0, "cases": {}}


def creer_image(largeur, hauteur):
    _image["largeur"] = largeur
    _image["hauteur"] = hauteur
    _image["appels"] = 0
    _image["cases"] = {}


def colorier(x, y):
    if _image["largeur"] == 0:
        raise RuntimeError("Il faut appeler creer_image(largeur, hauteur) avant colorier(x, y).")
    if not (0 <= x < _image["largeur"] and 0 <= y < _image["hauteur"]):
        raise IndexError(
            f"colorier({x}, {y}) sort de l'image : colonnes de 0 à {_image['largeur'] - 1}, "
            f"lignes de 0 à {_image['hauteur'] - 1}."
        )
    _image["appels"] = _image["appels"] + 1
    if (x, y) not in _image["cases"]:
        _image["cases"][(x, y)] = _image["appels"]


def afficher_image():
    entete = "    "
    for x in range(_image["largeur"]):
        entete = entete + f"{x:>4}"
    print(entete + "   <- x (colonne)")
    for y in range(_image["hauteur"]):
        ligne = f"{y:>4}"
        for x in range(_image["largeur"]):
            ligne = ligne + f"{_image['cases'].get((x, y), '.'):>4}"
        print(ligne)
    print("   ^ y (ligne, 0 en haut)")
