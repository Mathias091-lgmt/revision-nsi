# Dessine ta rue : version améliorée

Copie chaque cellule dans Capytale, dans l'ordre. Une cellule utilise les fonctions des cellules précédentes : exécute-les donc de haut en bas.
Les exercices 3 et 4 étaient justes : rien à changer.

## Exercice 1

L'énoncé autorise **uniquement** `forward`, `backward`, `left`, `right` : j'ai retiré `penup`, `goto` et `pendown`, inutiles ici car la tortue démarre déjà en (0, 0).

```python
from turtle import * # importation du module
setworldcoordinates(-50, -50, 50, 50) # taille du repère
setup(100*4,100*4)

forward(50)
left(90)
forward(50)
left(90)
forward(50)
left(90)
forward(50)
left(90)   # la tortue retrouve son orientation de départ

done()
```

## Exercice 2

Uniquement `goto` : j'ai retiré `pendown`, car le crayon est déjà baissé au départ.

```python
from turtle import * # importation du module
setworldcoordinates(-50, -50, 50, 50) # taille du repère
setup(100*4,100*4)

goto(50, 0)
goto(50, 50)
goto(0, 50)
goto(0, 0)

done()
```

## Exercice 5

L'énoncé demande un carré de 50 : c'est maintenant l'appel `carre(50)`. Le paramètre permet de changer la taille sans changer la fonction.

```python
from turtle import *
setworldcoordinates(-50, -50, 50, 50)
setup(400, 400)

def carre(taille):
    """Dessine un carré dont le côté mesure taille"""
    for i in range(4):
        forward(taille)
        left(90)

carre(50)
done()
```

## 3.1 Fonction fenetre

Nouveau : la fonction `rectangle`. Fenêtre, mur, porte et toit plat sont tous des rectangles : on écrit le tracé une seule fois.

```python
from turtle import * # importation du module
setworldcoordinates(-1, -1, 16, 50) # taille du repère
setup(15*10,50*10)

def rectangle(x, y, largeur, hauteur, contour, interieur):
    """Dessine un rectangle rempli, (x, y) est le coin inférieur gauche"""
    penup()
    goto(x, y)
    pendown()
    color(contour, interieur)
    begin_fill()
    for i in range(2):
        forward(largeur)
        left(90)
        forward(hauteur)
        left(90)
    end_fill()

def fenetre(x, y, contour, interieur):
    """Dessine une fenêtre carrée de 3 unités"""
    rectangle(x, y, 3, 3, contour, interieur)

fenetre(1, 2, "black", "lightblue")
done()
```

## 3.1 Fonction etage

```python
from turtle import * # importation du module
setworldcoordinates(-1, -1, 16, 50) # taille du repère
setup(15*10,50*10)

def etage(x, y, mur_contour, mur_interieur, fenetre_contour, fenetre_interieur):
    """Dessine un étage (15 x 5) avec 3 fenêtres"""
    rectangle(x, y, 15, 5, mur_contour, mur_interieur)
    for i in range(3):
        fenetre(x + 1.5 + i * 4.5, y + 1, fenetre_contour, fenetre_interieur)

etage(0, 0, "black", "orange", "black", "lightblue")
done()
```

## 3.1 Interface utilisateur : position de la porte

`demander_entier` généralise ta fonction `choisir_porte` : elle servira aussi pour les étages, le toit et le nombre d'immeubles.

```python
def demander_entier(message, mini, maxi):
    """Redemande jusqu'à obtenir un entier entre mini et maxi (compris)"""
    choix_possibles = [str(n) for n in range(mini, maxi + 1)]
    reponse = input(message)
    while reponse not in choix_possibles:
        print("Choix invalide : il faut un entier entre", mini, "et", maxi)
        reponse = input(message)
    return int(reponse)

def choisir_porte():
    """Demande la position de la porte"""
    return demander_entier("Position de la porte (0 = gauche, 1 = milieu, 2 = droite) : ", 0, 2)

print("Position choisie :", choisir_porte())
```

## 3.1 Fonction rdc

La position de la porte est maintenant un **paramètre** : la fonction dessine, l'interface pose les questions.

```python
from turtle import * # importation du module
setworldcoordinates(-1, -1, 16, 50) # taille du repère
setup(15*10,50*10)

def rdc(x, y, position_porte, mur_contour, mur_interieur,
        porte_contour, porte_interieur, fenetre_contour, fenetre_interieur):
    """Dessine le rez-de-chaussée (15 x 5) : une porte et deux fenêtres"""
    rectangle(x, y, 15, 5, mur_contour, mur_interieur)
    for i in range(3):
        position_x = x + 1.5 + i * 4.5
        if i == position_porte:
            rectangle(position_x, y, 3, 4, porte_contour, porte_interieur)
        else:
            fenetre(position_x, y + 1, fenetre_contour, fenetre_interieur)

rdc(0, 0, choisir_porte(), "black", "orange", "black", "brown", "black", "lightblue")
done()
```

## 3.1 Fonction toit

```python
from turtle import * # importation du module
setworldcoordinates(-1, -1, 16, 50) # taille du repère
setup(15*10,50*10)

def choisir_toit():
    """Demande la hauteur du toit"""
    return demander_entier("Hauteur du toit (0 ou 1 = plat, 2 à 10 = en pente) : ", 0, 10)

def toit(x, y, h, contour, interieur):
    """Dessine un toit plat si h <= 1, en pente si h > 1"""
    if h <= 1:
        rectangle(x, y, 15, 1, contour, interieur)
    else:
        penup()
        goto(x, y)              # on se place AVANT begin_fill
        pendown()
        color(contour, interieur)
        begin_fill()
        goto(x + 7.5, y + h)    # pointe au milieu
        goto(x + 15, y)
        goto(x, y)
        end_fill()

toit(0, 5, choisir_toit(), "black", "red")
done()
```

## 3.1 Immeuble complet (toutes les fonctions dans la même cellule)

```python
from turtle import * # importation du module
setworldcoordinates(-1, -1, 16, 50) # taille du repère
setup(17*10,51*10)
speed(10)

# ---------- 1. Outils de dessin ----------
def rectangle(x, y, largeur, hauteur, contour, interieur):
    """Dessine un rectangle rempli, (x, y) est le coin inférieur gauche"""
    penup()
    goto(x, y)
    pendown()
    color(contour, interieur)
    begin_fill()
    for i in range(2):
        forward(largeur)
        left(90)
        forward(hauteur)
        left(90)
    end_fill()

def fenetre(x, y, contour, interieur):
    """Dessine une fenêtre carrée de 3 unités"""
    rectangle(x, y, 3, 3, contour, interieur)

def etage(x, y, mur_contour, mur_interieur, fenetre_contour, fenetre_interieur):
    """Dessine un étage (15 x 5) avec 3 fenêtres"""
    rectangle(x, y, 15, 5, mur_contour, mur_interieur)
    for i in range(3):
        fenetre(x + 1.5 + i * 4.5, y + 1, fenetre_contour, fenetre_interieur)

def rdc(x, y, position_porte, mur_contour, mur_interieur,
        porte_contour, porte_interieur, fenetre_contour, fenetre_interieur):
    """Dessine le rez-de-chaussée (15 x 5) : une porte et deux fenêtres"""
    rectangle(x, y, 15, 5, mur_contour, mur_interieur)
    for i in range(3):
        position_x = x + 1.5 + i * 4.5
        if i == position_porte:
            rectangle(position_x, y, 3, 4, porte_contour, porte_interieur)
        else:
            fenetre(position_x, y + 1, fenetre_contour, fenetre_interieur)

def toit(x, y, h, contour, interieur):
    """Dessine un toit plat si h <= 1, en pente si h > 1"""
    if h <= 1:
        rectangle(x, y, 15, 1, contour, interieur)
    else:
        penup()
        goto(x, y)              # on se place AVANT begin_fill
        pendown()
        color(contour, interieur)
        begin_fill()
        goto(x + 7.5, y + h)    # pointe au milieu
        goto(x + 15, y)
        goto(x, y)
        end_fill()

# ---------- 2. Interface utilisateur ----------
COULEURS = ["black", "white", "gray", "red", "orange", "yellow", "green",
            "blue", "lightblue", "purple", "pink", "brown"]

def demander_entier(message, mini, maxi):
    """Redemande jusqu'à obtenir un entier entre mini et maxi (compris)"""
    choix_possibles = [str(n) for n in range(mini, maxi + 1)]
    reponse = input(message)
    while reponse not in choix_possibles:
        print("Choix invalide : il faut un entier entre", mini, "et", maxi)
        reponse = input(message)
    return int(reponse)

def demander_couleur(message):
    """Redemande jusqu'à obtenir une couleur de la liste COULEURS"""
    reponse = input(message)
    while reponse not in COULEURS:
        print("Couleur inconnue. Choix possibles :", COULEURS)
        reponse = input(message)
    return reponse

def choisir_porte():
    """Demande la position de la porte"""
    return demander_entier("Position de la porte (0 = gauche, 1 = milieu, 2 = droite) : ", 0, 2)

def choisir_toit():
    """Demande la hauteur du toit"""
    return demander_entier("Hauteur du toit (0 ou 1 = plat, 2 à 10 = en pente) : ", 0, 10)

# ---------- 3. Immeuble ----------
def immeuble(x, y):
    """Pose toutes les questions, puis dessine un immeuble complet"""
    nb_etages = demander_entier("Nombre d'étages (0 à 6) : ", 0, 6)
    position_porte = choisir_porte()
    hauteur_toit = choisir_toit()

    print("Couleurs possibles :", COULEURS)
    mur_contour = demander_couleur("Contour des murs : ")
    mur_interieur = demander_couleur("Intérieur des murs : ")
    porte_contour = demander_couleur("Contour de la porte : ")
    porte_interieur = demander_couleur("Intérieur de la porte : ")
    fenetre_contour = demander_couleur("Contour des fenêtres : ")
    fenetre_interieur = demander_couleur("Intérieur des fenêtres : ")
    toit_contour = demander_couleur("Contour du toit : ")
    toit_interieur = demander_couleur("Intérieur du toit : ")

    rdc(x, y, position_porte, mur_contour, mur_interieur,
        porte_contour, porte_interieur, fenetre_contour, fenetre_interieur)
    for i in range(1, nb_etages + 1):
        etage(x, y + 5 * i, mur_contour, mur_interieur, fenetre_contour, fenetre_interieur)
    toit(x, y + 5 * (nb_etages + 1), hauteur_toit, toit_contour, toit_interieur)

immeuble(0, 0)
done()
```

## 3.2 Projet final : la rue

```python
from turtle import * # importation du module
# 4 immeubles de 15 + 3 espaces de 3 = 69 unités de large
# rez-de-chaussée (5) + 6 étages (30) + toit (10) = 45 unités de haut
setworldcoordinates(-1, -1, 71, 47) # taille du repère
setup(72*12,48*12)                  # même échelle sur les deux axes
speed(10)

# ---------- 1. Outils de dessin ----------
def rectangle(x, y, largeur, hauteur, contour, interieur):
    """Dessine un rectangle rempli, (x, y) est le coin inférieur gauche"""
    penup()
    goto(x, y)
    pendown()
    color(contour, interieur)
    begin_fill()
    for i in range(2):
        forward(largeur)
        left(90)
        forward(hauteur)
        left(90)
    end_fill()

def fenetre(x, y, contour, interieur):
    """Dessine une fenêtre carrée de 3 unités"""
    rectangle(x, y, 3, 3, contour, interieur)

def etage(x, y, mur_contour, mur_interieur, fenetre_contour, fenetre_interieur):
    """Dessine un étage (15 x 5) avec 3 fenêtres"""
    rectangle(x, y, 15, 5, mur_contour, mur_interieur)
    for i in range(3):
        fenetre(x + 1.5 + i * 4.5, y + 1, fenetre_contour, fenetre_interieur)

def rdc(x, y, position_porte, mur_contour, mur_interieur,
        porte_contour, porte_interieur, fenetre_contour, fenetre_interieur):
    """Dessine le rez-de-chaussée (15 x 5) : une porte et deux fenêtres"""
    rectangle(x, y, 15, 5, mur_contour, mur_interieur)
    for i in range(3):
        position_x = x + 1.5 + i * 4.5
        if i == position_porte:
            rectangle(position_x, y, 3, 4, porte_contour, porte_interieur)
        else:
            fenetre(position_x, y + 1, fenetre_contour, fenetre_interieur)

def toit(x, y, h, contour, interieur):
    """Dessine un toit plat si h <= 1, en pente si h > 1"""
    if h <= 1:
        rectangle(x, y, 15, 1, contour, interieur)
    else:
        penup()
        goto(x, y)              # on se place AVANT begin_fill
        pendown()
        color(contour, interieur)
        begin_fill()
        goto(x + 7.5, y + h)    # pointe au milieu
        goto(x + 15, y)
        goto(x, y)
        end_fill()

# ---------- 2. Interface utilisateur ----------
COULEURS = ["black", "white", "gray", "red", "orange", "yellow", "green",
            "blue", "lightblue", "purple", "pink", "brown"]

def demander_entier(message, mini, maxi):
    """Redemande jusqu'à obtenir un entier entre mini et maxi (compris)"""
    choix_possibles = [str(n) for n in range(mini, maxi + 1)]
    reponse = input(message)
    while reponse not in choix_possibles:
        print("Choix invalide : il faut un entier entre", mini, "et", maxi)
        reponse = input(message)
    return int(reponse)

def demander_couleur(message):
    """Redemande jusqu'à obtenir une couleur de la liste COULEURS"""
    reponse = input(message)
    while reponse not in COULEURS:
        print("Couleur inconnue. Choix possibles :", COULEURS)
        reponse = input(message)
    return reponse

def choisir_porte():
    """Demande la position de la porte"""
    return demander_entier("Position de la porte (0 = gauche, 1 = milieu, 2 = droite) : ", 0, 2)

def choisir_toit():
    """Demande la hauteur du toit"""
    return demander_entier("Hauteur du toit (0 ou 1 = plat, 2 à 10 = en pente) : ", 0, 10)

# ---------- 3. Immeuble ----------
def immeuble(x, y):
    """Pose toutes les questions, puis dessine un immeuble complet"""
    nb_etages = demander_entier("Nombre d'étages (0 à 6) : ", 0, 6)
    position_porte = choisir_porte()
    hauteur_toit = choisir_toit()

    print("Couleurs possibles :", COULEURS)
    mur_contour = demander_couleur("Contour des murs : ")
    mur_interieur = demander_couleur("Intérieur des murs : ")
    porte_contour = demander_couleur("Contour de la porte : ")
    porte_interieur = demander_couleur("Intérieur de la porte : ")
    fenetre_contour = demander_couleur("Contour des fenêtres : ")
    fenetre_interieur = demander_couleur("Intérieur des fenêtres : ")
    toit_contour = demander_couleur("Contour du toit : ")
    toit_interieur = demander_couleur("Intérieur du toit : ")

    rdc(x, y, position_porte, mur_contour, mur_interieur,
        porte_contour, porte_interieur, fenetre_contour, fenetre_interieur)
    for i in range(1, nb_etages + 1):
        etage(x, y + 5 * i, mur_contour, mur_interieur, fenetre_contour, fenetre_interieur)
    toit(x, y + 5 * (nb_etages + 1), hauteur_toit, toit_contour, toit_interieur)

# ---------- 4. Rue ----------
def rue():
    """Demande le nombre d'immeubles et construit la rue"""
    print("===== DESSINE TA RUE =====")
    nombre = demander_entier("Nombre d'immeubles (1 à 4) : ", 1, 4)
    rectangle(-1, -1, 72, 1, "gray", "gray")   # le trottoir
    for i in range(nombre):
        print("--- Immeuble", i + 1, "sur", nombre, "---")
        immeuble(1 + i * 18, 0)                # 15 de large + 3 d'espace
    print("Ta rue est terminée !")

rue()
done()
```
