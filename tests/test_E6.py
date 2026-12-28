from outils import *


def test_E6():
    m = charger("E6")
    if not (m.type_1 or m.type_2 or m.type_3):
        echec("Les réponses sont vides : à toi de jouer !")
    types = ["SyntaxError", "TypeError", "SyntaxError"]
    lignes = ["from pixel_art import *", "creer_image(5, 5)", "for y in range(3):"]
    for i in range(3):
        if getattr(m, f"type_{i + 1}") != types[i]:
            echec(f"Le type de l'erreur de la ligne {i + 1} n'est pas le bon.\n"
                  "Indice : Python refuse-t-il de LIRE la ligne, ou plante-t-il en l'EXÉCUTANT ?")
    for i in range(3):
        if getattr(m, f"ligne_{i + 1}").replace(" ", "") != lignes[i].replace(" ", ""):
            echec(f"Les types sont bons. La correction de la ligne {i + 1} est à revoir.")
