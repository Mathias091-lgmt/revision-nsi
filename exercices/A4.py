"""A4 - Table de multiplication

Écris la fonction table(n) qui AFFICHE (print) la table de n, de 1 à 10.

Exemple : table(7) affiche
    7 x 1 = 7
    7 x 2 = 14
    ...
    7 x 10 = 70

Respecte les espaces et la lettre x.

Vérifier : python verifier.py A4
"""

def table(n):
    for x in range(1,11):
        print(n,"x",x,"=",n*x)
            
table(7)
