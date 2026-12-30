"""A5 - Somme de 1 à n

Écris la fonction somme(n) qui renvoie 1 + 2 + 3 + ... + n, avec une boucle.

Exemple : somme(10) renvoie 55

Vérifier : python verifier.py A5
"""

def somme(n):
    somme=0
    for x in range(1,n+1):
        somme=somme+x
    return somme
print(somme(4))
