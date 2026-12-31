"""A7 - Triangle d'étoiles

Écris la fonction triangle(n) qui AFFICHE un triangle de n lignes.

Exemple : triangle(3) affiche
    *
    **
    ***
(sans espace au début des lignes)

Vérifier : python verifier.py A7
"""

def triangle(n):
    for x in range(1,n+1):
        print("*"* x)
    return triangle
