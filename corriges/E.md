# Corrigé des exercices E (à lire après avoir répondu)

Rappel : `colorier(x, y)`, x = colonne, y = ligne, ligne 0 en haut.

## E1

| i | x = 4 - i | y = 2 * i | Case | Ordre |
|---|---|---|---|---|
| 0 | 4 | 0 | (4, 0) | 1 |
| 1 | 3 | 2 | (3, 2) | 2 |
| 2 | 2 | 4 | (2, 4) | 3 |

```
     0 1 2 3 4
0    . . . . 1
1    . . . . .
2    . . . 2 .
3    . . . . .
4    . . 3 . .
```

## E2

| i | `i < 3` ? | Case | Ordre |
|---|---|---|---|
| 0 | vrai | (0, 0) | 1 |
| 1 | vrai | (1, 1) | 2 |
| 2 | vrai | (2, 2) | 3 |
| 3 | **faux** (3 < 3) | (3, 3) | 4 |
| 4 | faux | (3, 4) | 5 |

```
     0 1 2 3 4
0    1 . . . .
1    . 2 . . .
2    . . 3 . .
3    . . . 4 .
4    . . . 5 .
```

Dans le `else`, la colonne reste 3 : le dessin descend tout droit.

## E3

La boucle extérieure porte sur i, donc sur la **colonne**. Pour chaque colonne, j parcourt les 3 lignes : on remplit colonne par colonne.

```
     0  1  2  3  4
0    1  4  7 10 13
1    2  5  8 11 14
2    3  6  9 12 15
3    .  .  .  .  .
4    .  .  .  .  .
```

## E4

3 colonnes, donc x prend 3 valeurs ; 4 lignes, donc y prend 4 valeurs.

```python
for x in range(3):
    for y in range(4):
        colorier(x, y)
```

Échanger l'ordre des deux boucles donne le même rectangle, mais un autre ordre de coloriage. Piège : `colorier(y, x)` donne 4 colonnes et 3 lignes.

## E5

`x + z != y` devient `2 + 2 != 4`, puis `4 != 4` : **faux**. On passe donc au `else`, et le programme affiche `B`.

## E6

| Ligne | Type | Explication | Correction |
|---|---|---|---|
| 1. `from pixel_art import` | `SyntaxError` | on ne dit pas quoi importer | `from pixel_art import *` |
| 2. `creer_image(5)` | `TypeError` | la fonction attend 2 arguments | `creer_image(5, 5)` |
| 3. `for y in range(3)` | `SyntaxError` | il manque les deux-points | `for y in range(3):` |

Une `SyntaxError` empêche tout le programme de démarrer. Le `TypeError` n'apparaît qu'à l'exécution, une fois les erreurs de syntaxe corrigées.
