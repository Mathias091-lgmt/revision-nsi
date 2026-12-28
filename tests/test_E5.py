from outils import *


def test_E5():
    m = charger("E5")
    if m.test_vrai is None:
        echec("Complète test_vrai : à toi de jouer !")
    if m.test_vrai is not False:
        echec("Question 1 : remplace x, y et z par leurs valeurs, puis calcule.\n"
              "Indice : que veut dire != ? (erreur n° 11)")
    if m.affichage != "B":
        echec("Question 1 réussie. Question 2 : quelle branche est exécutée d'après ta réponse ?")
