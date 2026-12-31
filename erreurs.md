# Mes erreurs récurrentes

À relire 2 minutes avant chaque séance. La colonne « Vu le » se remplit quand l'erreur revient.

| N° | Erreur | Question à me poser en me relisant | Vu le |
|---|---|---|---|
| 1 | `or` / `and` incomplet | Y a-t-il une comparaison complète **de chaque côté** ? | |
| 2 | `=` qui écrase | Est-ce que `sortie` apparaît aussi **à droite** du `=` ? | |
| 3 | Mauvaise variable de boucle | Ma boucle me donne-t-elle un **élément** ou un **indice** ? | |
| 4 | Parenthèses oubliées | Qu'est-ce que Python calcule en premier ? | |
| 5 | Colonne / ligne inversées | x = colonne, y = ligne ? | |
| 6 | Répéter à la main | Est-ce que ça marche encore si n = 100 ? | |
| 7 | Liste remplie à la main | Où est mon `append` ? | |
| 8 | `if` / `elif` mal placé | Combien d'espaces devant ? Mon `elif` a-t-il une condition ? | |
| 9 | `print` au lieu de `return` | La fonction **rend**-elle le résultat ou le montre-t-elle ? | |
| 10 | Syntaxe | `:` ? `*` ? `()` ? bon nombre d'arguments ? | |
| 11 | Lecture de `if / else` | J'ai remplacé les variables par leurs valeurs ? | |
| 12 | Listes de listes, `return`, `append` | Où est `total = 0` ? Où est le `return` ? | |

---

## 1. `or` / `and` sans comparaison complète

```python
# FAUX
if n == 5 or 10 or 15:
if a1 and a2 < 18:

# JUSTE
if n == 5 or n == 10 or n == 15:
if a1 < 18 and a2 < 18:
```

**Pourquoi ?** Python lit `(n == 5) or (10) or (15)`. Un nombre différent de 0 compte comme vrai : la condition est donc **toujours vraie**. De même, `a1 and a2 < 18` ne compare que `a2`.

## 2. `=` qui écrase au lieu d'accumuler

```python
# FAUX : il ne reste que le dernier morceau
sortie = mot[i] + tiret

# JUSTE
sortie = sortie + lettre + tiret
```

**Pourquoi ?** `=` remplace l'ancienne valeur. Image : une ardoise qu'on efface à chaque tour, au lieu d'un carnet où l'on écrit à la suite.

## 3. Mauvais nom de variable de boucle

```python
# FAUX : i n'existe pas (NameError)
for lettre in mot:
    print(mot[i])

# JUSTE (élément)              # JUSTE (indice)
for lettre in mot:             for i in range(len(mot)):
    print(lettre)                  print(mot[i])
```

**Pourquoi ?** `for lettre in mot` donne directement la lettre. `for i in range(len(mot))` donne une position, qu'il faut transformer en lettre avec `mot[i]`.

## 4. Parenthèses oubliées

```python
# FAUX
print(plus * i+1)

# JUSTE
print(plus * (i + 1))
```

**Pourquoi ?** `*` passe avant `+`. Python calcule `(plus * i) + 1` : une chaîne plus un nombre, donc `TypeError`.

## 5. Colonne et ligne inversées

```python
# Je veux la case colonne 3, ligne 1
colorier(1, 3)   # FAUX
colorier(3, 1)   # JUSTE
```

**Pourquoi ?** x = colonne (je me déplace →), y = ligne (je descends ↓). La ligne 0 est en haut.

## 6. Écrire à la main ce qu'une boucle ferait

```python
# FAUX : ne marche que pour n = 3
print("*")
print("**")
print("***")

# JUSTE
for i in range(n):
    print("*" * (i + 1))
```

**Pourquoi ?** L'énoncé dit « pour n ». Le programme doit marcher pour toutes les valeurs de n.

## 7. Liste remplie à la main

```python
# FAUX
pairs = [0, 2, 4, 6, 8]

# JUSTE
pairs = []
for i in range(5):
    pairs.append(2 * i)
```

**Pourquoi ?** Même raison que le n° 6 : on note la méthode, pas le résultat.

## 8. `if` hors de la boucle, `elif` mal aligné ou sans condition

```python
# FAUX : le if n'est exécuté qu'une fois, après la boucle
for x in L:
    print(x)
if x > 0:
    compteur = compteur + 1

# JUSTE
for x in L:
    if x > 0:
        compteur = compteur + 1
```

```python
# FAUX                          # JUSTE
if age < 3:                     if age < 3:
    print("Bébé")                   print("Bébé")
    elif age < 12:              elif age < 12:
        print("Enfant")             print("Enfant")
elif:                           else:
    print("Autre")                  print("Autre")
```

**Pourquoi ?** L'indentation (les espaces au début de la ligne) dit à Python ce qui est **dans** quoi. `elif` s'aligne sur son `if` et a toujours une condition ; `else` n'en a jamais.

## 9. `print` au lieu de `return`

```python
# FAUX : affiche 9 mais renvoie None
def carre(x):
    print(x * x)

# JUSTE
def carre(x):
    return x * x
```

**Pourquoi ?** `print` montre le résultat à l'écran ; `return` le donne au programme, qui peut alors le réutiliser : `carre(3) + 1`. Avec `print`, `carre(3)` vaut `None` et l'addition échoue.

## 10. Syntaxe et appels

| Faux | Juste | Erreur obtenue |
|---|---|---|
| `for i in range(3)` | `for i in range(3):` | `SyntaxError` |
| `3x` | `3 * x` | `SyntaxError` |
| `from pixel_art import` | `from pixel_art import *` | `SyntaxError` |
| `creer_image(5)` | `creer_image(5, 5)` | `TypeError` (il manque un argument) |
| `afficher_image` | `afficher_image()` | **aucune erreur**, mais rien ne s'affiche |

## 11. Lire un `if / else`

```python
x = 2
z = 2
y = 4
if x + z != y:      # 2 + 2 != 4  ->  4 != 4  ->  False
    print("A")
else:
    print("B")      # c'est B qui s'affiche
```

**Méthode :** remplacer les variables par leurs valeurs, calculer, écrire Vrai ou Faux dans la marge, puis seulement choisir la branche.

## 12. Listes de listes, `return` et `append`

```python
# FAUX : les sommes s'ajoutent d'une liste à l'autre
total = 0
for ligne in LL:
    for x in ligne:
        total = total + x
    resultat.append(total)

# JUSTE : un résultat PAR liste interne, donc on remet à zéro pour chaque liste
for ligne in LL:
    total = 0
    for x in ligne:
        total = total + x
    resultat.append(total)
```

```python
# FAUX : la fonction s'arrête au premier tour
for x in L:
    total = total + x
    return total

# JUSTE
for x in L:
    total = total + x
return total
```

```python
L = L.append(x)   # FAUX : append modifie L et renvoie None, donc L devient None
L.append(x)       # JUSTE
```

---

## Nouvelles erreurs repérées en séance

**29/12, projet turtle « Dessine ta rue »**

- Virgule oubliée entre deux chaînes : `"red""red"` devient `"redred"`, une couleur qui n'existe pas. Juste : `"red", "red"`.
- Contrainte de l'énoncé non respectée : `goto` utilisé alors que seuls `forward`, `backward`, `left`, `right` étaient autorisés. Réflexe : souligner « uniquement » dans l'énoncé.
- Limite annoncée mais pas vérifiée : « maximum 4 » dans le message, mais 9 était accepté.

**29/12, interrogation blanche sur le projet**

- `str` et `int` confondus : `int("2")` renvoie `2`, pas `"2"`. `input` renvoie toujours une chaîne.
- Virgule décimale : `0,5` donne deux arguments, 0 et 5. Juste : `0.5` (ou `1/2`).
- Fonction appelée sans exister : `poignee(...)` donne une `NameError`. Réflexe : quelle fonction existante fait déjà ce travail ?
- x et y mélangés dans `goto(x + 7.5, y + h)` : la hauteur est `y + h`, le 7.5 ne sert que pour x.
- Question à plusieurs parties : compter les questions et répondre à toutes.

**Révision du contrôle, séance 1 (A1)**

- `%` confondu avec `//` : `7 % 2` vaut 1 (le reste), `7 // 2` vaut 3 (le quotient).
- `=` au lieu de `==` dans une condition.
- Guillemets oubliés : `return pair` cherche une variable `pair` (`NameError`).
- Ordre des `elif` (A2) : commencer par `note >= 10` capture aussi 18. La première condition vraie l'emporte : ranger les seuils du plus grand au plus petit. Corrigé seul au 2e essai.

**30/12, exercice A3 (cinéma)**

- Signe à l'envers : `=<` n'existe pas en Python. Réflexe : l'écrire comme on le dit, « inférieur ou égal ».
- « Moins de » et « au plus » confondus. Réflexe : tester la valeur limite, ici 18.
- `elif` trop long : quand on arrive au `elif`, on sait déjà que le test du `if` est faux. Inutile de le redire.
- `else` mal aligné : il se met sous son `if`, au même niveau.
- Texte renvoyé différent de l'énoncé : recopier le texte exact, au caractère près.
- `print(...)` décalé sous la fonction : il en fait partie, et après un `return` il ne s'exécute jamais. Réflexe : les appels de test se collent à la marge.

**30/12, exercice A4 (table de multiplication)**

- `x` écrit pour multiplier : en Python, multiplier s'écrit `*`. La lettre `x` est un nom de variable, ou du texte entre guillemets.
- Calcul fait mais pas affiché. Réflexe : l'énoncé dit « affiche » → `print` ; « renvoie » → `return`.
- `print(f(7))` alors que `f` affiche déjà : un `None` apparaît en plus. Appeler seulement `f(7)`.
- Deux-points après un calcul : ils ne vont qu'après `def`, `if`, `elif`, `else`, `for`, `while`.
- `return` dans une boucle : la fonction s'arrête au premier tour.

**30/12, exercice A5 (somme de 1 à n)**

- Pas de variable « tirelire » : pour additionner dans une boucle, il faut un `total` créé avant la boucle et modifié à chaque tour.
- `for n in range(...)` alors que `n` est le paramètre : la valeur donnée est écrasée. Prendre un autre nom, par exemple `x`.
- `"n + "` entre guillemets : c'est du texte, pas un calcul.
- `range(0)` est vide : la boucle ne tourne pas, et la fonction renvoie `None`.
- `return` tout seul renvoie `None` : il faut écrire ce qu'on renvoie, juste après, sur la même ligne.

**31/12, A5 refait sur papier (premier jet)**

- Paramètre oublié : `def somme():` alors que la fonction utilise `n`. Réflexe : recopier l'en-tête de l'énoncé, `somme(n)`.
- Deux noms pour la même tirelire : créée avec `somme`, utilisée avec `total`. Réflexe : choisir un nom et entourer chaque apparition sur la feuille.
- Ligne sous le `for` pas décalée. Réflexe : après chaque `:`, la ligne suivante se décale.
- `print` à la place de `return`, alors que l'énoncé dit « renvoie ».

**31/12, A3 refait sans aide**

- `<=` à la place de `<` pour « moins de 18 ans » : **deuxième fois**. Réflexe : tester 18 pile avant de rendre.

**31/12, exercice A7 (triangle, réussi)**

- `return triangle` en trop : une fonction qui affiche n'a pas besoin de `return`. Et `triangle` est le nom de la fonction, pas un résultat.
