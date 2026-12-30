"""A1 - Pair ou impair

Écris la fonction pair_ou_impair(n) qui renvoie "pair" ou "impair".

Exemple : pair_ou_impair(7) renvoie "impair"

Vérifier : python verifier.py A1
"""

def pair_ou_impair(n):
    if n%2==0:
        return "pair"
    else: 
        return "impair"
