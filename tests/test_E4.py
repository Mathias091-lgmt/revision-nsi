from outils import *


def test_E4():
    import ast

    import pixel_art

    f = fonction("E4", "rectangle")
    if any(isinstance(n, ast.Constant) and n.value is ... for n in ast.walk(arbre("E4"))):
        echec("Il reste des ... à remplacer : à toi de jouer !")
    appeler("E4", "rectangle", f, ())
    cases = set(pixel_art._image["cases"])
    if cases == {(x, y) for x in range(4) for y in range(3)}:
        echec("Ton rectangle a 4 colonnes et 3 lignes.\nIndice : x est-il la colonne ou la ligne ? (erreur n° 5)")
    if cases != {(x, y) for x in range(3) for y in range(4)}:
        echec(f"Tu colories {len(cases)} case(s), il en faut 12 (3 colonnes, 4 lignes), en partant de (0, 0).\n"
              "Indice : combien de valeurs prend x ? Et y ?")
