# Fiche de synthèse NSI

Convention : `# →` indique la valeur obtenue.

## 1. Variables et types

| Type | Nom | Exemple | Conversion |
|---|---|---|---|
| `int` | entier | `7` | `int("7")` |
| `float` | nombre à virgule | `9.5` | `float("9.5")` |
| `str` | chaîne de caractères | `"NSI"` | `str(7)` |
| `bool` | booléen (vrai / faux) | `True` | – |
| `list` | liste, modifiable | `[1, 2]` | `list("ab")` |
| `tuple` | n-uplet, non modifiable | `(1, 2)` | `tuple([1, 2])` |

| Opération | Sens | Exemple |
|---|---|---|
| `/` | division, donne toujours un `float` | `6 / 2` donne `3.0` |
| `//` | quotient de la division entière | `17 // 5` donne `3` |
| `%` | reste de la division entière | `17 % 5` donne `2` |
| `**` | puissance | `2 ** 3` donne `8` |

```python
"3" + "4"        # → "34"
3 * "ab"         # → "ababab"
int("3") + 4     # → 7
round(3.14159, 2)  # → 3.14
```

`input()` renvoie **toujours une chaîne** : pour un entier, écrire `int(input("n ? "))`.

`=` range une valeur dans une variable ; `==` pose la question « est-ce égal ? ».

## 2. Conditions

```python
temperature = 12
if temperature < 0:
    etat = "gel"
elif temperature < 15:      # testé seulement si le if est faux
    etat = "frais"
else:                       # tous les autres cas, jamais de condition
    etat = "doux"
etat    # → "frais"
```

| Mot | Vrai quand… |
|---|---|
| `A and B` | les deux sont vrais |
| `A or B` | au moins un est vrai |
| `not A` | A est faux |

- Une comparaison complète **de chaque côté** : `n == 5 or n == 10`.
- Avec `elif`, seule la **première** branche vraie est exécutée : l'ordre des tests compte.
- Contraire de `a < 18 and b < 18` : `a >= 18 or b >= 18`.

## 3. Boucles

| `range` | Valeurs |
|---|---|
| `range(4)` | 0, 1, 2, 3 |
| `range(1, 5)` | 1, 2, 3, 4 (la fin est **exclue**) |
| `range(1, 10, 3)` | 1, 4, 7 |
| `range(5, 0, -2)` | 5, 3, 1 |

| Besoin | Boucle |
|---|---|
| Je connais le nombre de tours | `for` |
| Je répète **tant que** quelque chose est vrai | `while` |

```python
argent = 20
semaines = 0
while argent < 50:          # il faut que argent change dans la boucle,
    argent = argent + 8     # sinon la boucle est infinie
    semaines = semaines + 1
semaines    # → 4
```

Tableau de trace de ce programme :

| Tour | `argent < 50` ? | `argent` | `semaines` |
|---|---|---|---|
| avant | – | 20 | 0 |
| 1 | 20 < 50 vrai | 28 | 1 |
| 2 | 28 < 50 vrai | 36 | 2 |
| 3 | 36 < 50 vrai | 44 | 3 |
| 4 | 44 < 50 vrai | 52 | 4 |
| fin | 52 < 50 faux | 52 | 4 |

- `break` : on **sort** de la boucle.
- `continue` : on passe directement au **tour suivant**.

```python
vus = []
for i in range(6):
    if i == 1:
        continue
    if i == 4:
        break
    vus.append(i)
vus    # → [0, 2, 3]
```

**Boucles imbriquées** : pour chaque tour de la boucle extérieure, la boucle intérieure fait **tous** ses tours. Image : l'aiguille des heures et celle des minutes.

```python
couples = []
for i in range(2):
    for j in range(3):
        couples.append((i, j))
couples    # → [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2)]
```

## 4. Chaînes de caractères

| Indice | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| Lettre | L | Y | C | E | E |
| Indice négatif | -5 | -4 | -3 | -2 | -1 |

```python
mot = "LYCEE"
len(mot)      # → 5
mot[0]        # → "L"
mot[-1]       # → "E"
mot[1:3]      # → "YC"
mot[:2]       # → "LY"
mot[2:]       # → "CEE"
"C" in mot    # → True
```

- Dernier indice : `len(mot) - 1`. `mot[5]` donne une `IndexError`.
- Une chaîne est **immuable** (non modifiable) : `mot[0] = "l"` donne une `TypeError`. On construit une **nouvelle** chaîne.
- `mot.upper()` met en majuscules, `mot.lower()` en minuscules (à vérifier avec le prof).

## 5. Listes et tuples

```python
L = [4, 7, 1]
L.append(9)       # modifie L ; ne jamais écrire L = L.append(9)
L                 # → [4, 7, 1, 9]
L[0] = 5          # une liste est modifiable
L + [2, 3]        # → [5, 7, 1, 9, 2, 3]
L[1:3]            # → [7, 1]
7 in L            # → True
len(L)            # → 4
min(L)            # → 1
max(L)            # → 9
sum(L)            # → 22
```

**Compréhension** : `[EXPRESSION for x in SÉQUENCE if CONDITION]`

```python
[x + 10 for x in [1, 2, 3]]            # → [11, 12, 13]
[x for x in [4, 12, 7, 20] if x > 10]  # → [12, 20]
```

**Listes de listes** : `T[ligne][colonne]`

```python
T = [[1, 2, 3], [4, 5, 6]]
T[1]           # → [4, 5, 6]
T[1][2]        # → 6
len(T)         # → 2
len(T[0])      # → 3
```

| Je veux… | L'accumulateur (`total = 0`) se place… |
|---|---|
| **un** résultat pour tout | avant les deux boucles |
| un résultat **par liste interne** | dans la boucle extérieure |

**Tuples** : comme une liste, mais **immuable**.

```python
point = (3, 8)
a, b = point      # dépaquetage : une variable par valeur
a                 # → 3
b                 # → 8
```

| | Liste `[ ]` | Tuple `( )` | Chaîne `" "` |
|---|---|---|---|
| Lire `s[0]`, tranches, `len`, `in` | oui | oui | oui |
| Modifier `s[0] = …` | oui | non | non |
| `append` | oui | non | non |

`count`, `index`, `pop`, `insert`, `remove`, `sort` : **demander au prof** si elles sont autorisées. Savoir faire sans.

## 6. Fonctions

```python
def prix_total(prix, quantite):    # prix et quantite : les PARAMÈTRES
    total = prix * quantite        # total : variable LOCALE, elle n'existe qu'ici
    return total                   # rend le résultat et ARRÊTE la fonction

prix_total(3, 4)        # → 12
prix_total(3, 4) + 1    # → 13
```

- 3 et 4 sont les **arguments** : les valeurs données lors de l'appel.
- Une fonction sans `return` renvoie `None`.
- `return a, b` renvoie un tuple.

| Question posée | Dans la boucle | Après la boucle |
|---|---|---|
| Calcul (somme, compteur…) | on accumule | `return resultat` |
| « Existe-t-il ? » | `return True` si trouvé | `return False` |
| « Tous ? » | `return False` si contre-exemple | `return True` |

## 7. Les quatre modèles

**A. Compteur** — « combien de… »

```python
L = [12, 5, 18, 9]
compteur = 0
for x in L:
    if x >= 10:
        compteur = compteur + 1
compteur    # → 2
```

**B. Construire / filtrer** — « donner la liste / la chaîne de… »

```python
L = [12, 5, 18, 9]
sortie = []
for x in L:
    if x >= 10:
        sortie.append(x)
sortie    # → [12, 18]
```

**C. Champion** — « le plus… »

```python
mots = ["le", "chat", "dort", "ici"]
meilleur = mots[0]
for m in mots:
    if len(m) > len(meilleur):    # strictement : en cas d'égalité, on garde le premier
        meilleur = m
meilleur    # → "chat"
```

**D. Avec indices** — la **position** compte

```python
noms = ["Ana", "Léo"]
ages = [15, 16]
sortie = []
for i in range(len(noms)):
    sortie.append(noms[i] + " " + str(ages[i]))
sortie    # → ["Ana 15", "Léo 16"]
```

## 8. pixel_art

`colorier(x, y)` : **x = colonne (→), y = ligne (↓)**, ligne 0 **en haut**.

```python
from pixel_art import *
creer_image(4, 2)
for y in range(2):
    for x in range(4):
        colorier(x, y)
afficher_image()
```

La boucle **intérieure** porte sur x : on remplit donc **ligne par ligne** (1 2 3 4, puis 5 6 7 8). Si la boucle intérieure porte sur y, on remplit colonne par colonne.

## 9. Erreurs Python

| Erreur | Cause fréquente |
|---|---|
| `SyntaxError` | `:` oublié, parenthèse non fermée, `elif` sans condition |
| `IndentationError` | mauvais décalage (c'est une sorte de `SyntaxError`) |
| `NameError` | variable jamais créée ou mal orthographiée |
| `TypeError` | types incompatibles (`"a" + 1`), mauvais nombre d'arguments, modification d'un tuple |
| `IndexError` | indice trop grand : `L[len(L)]` |
| `ValueError` | conversion impossible : `int("abc")` |
| `ZeroDivisionError` | division par 0, par exemple la moyenne d'une liste vide |

Une `SyntaxError` est détectée **avant** l'exécution : aucune ligne du programme n'est exécutée.

## 10. Méthode pour chaque exercice

1. Dire la phrase en français.
2. Choisir le modèle (A, B, C ou D).
3. Écrire le squelette : initialisation, boucle, `return`.
4. Dérouler l'exemple de l'énoncé à la main.
5. Tester un cas normal, un cas limite, un cas vide.
