"""A3 - Tarif de cinéma

Deux personnes vont au cinéma. Un mineur a moins de 18 ans.
    - deux mineurs : 8 € chacun
    - un seul mineur : 17 € en tout
    - aucun mineur : 20 € en tout

Écris la fonction cinema(a1, a2) qui renvoie "8 € chacun", "17 €" ou "20 €".

Exemples : cinema(15, 16) renvoie "8 € chacun"
           cinema(15, 30) renvoie "17 €"
           cinema(30, 40) renvoie "20 €"

Vérifier : python verifier.py A3
"""

def cinema(a1, a2):
    if a1<=18 and a2<=18:
        return "* euros chacun"
    elif a1<=18 or a1>18 and a2<=18 or a2>18:
           return"17 euros en tout"
    else:
        return"20 euros en tout"
    
    print(cinema(16,15))
