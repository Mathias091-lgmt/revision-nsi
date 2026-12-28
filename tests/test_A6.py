from outils import *


def test_A6():
    import builtins

    f = fonction("A6", "demander")
    essais = [
        (["7", "12"], 12), (["3"], 3), (["1"], 1), (["5"], 5), (["10"], 10), (["15"], 15),
        (["0", "6", "9", "16", "-2", "4"], 4),
    ]
    ancien_input = builtins.input
    for saisies, attendu in essais:
        restantes = list(saisies)

        def faux_input(message=""):
            if not restantes:
                raise EOFError("plus de saisie")
            return restantes.pop(0)

        builtins.input = faux_input
        try:
            obtenu = f()
        except EOFError:
            echec(f"L'utilisateur tape {', '.join(saisies)} : ta fonction refuse {saisies[-1]} et redemande encore.\n"
                  "Indice : ta condition compare-t-elle n à chaque borne ? Hésites-tu entre and et or ?")
        except TypeError as erreur:
            echec(f"TypeError : {erreur}\nIndice : quel est le type de ce que renvoie input() ?")
        except Exception as erreur:
            echec(f"{type(erreur).__name__} : {erreur}")
        finally:
            builtins.input = ancien_input
        if restantes:
            echec(f"L'utilisateur tape {', '.join(saisies)} : ta fonction accepte trop tôt et renvoie {obtenu!r}.\n"
                  "Indice : pour quelles valeurs faut-il redemander ? Dis la phrase en français.")
        if obtenu != attendu or isinstance(obtenu, str):
            echec(f"L'utilisateur tape {', '.join(saisies)} : attendu {attendu!r}, obtenu {obtenu!r}.\n"
                  "Indice : n'oublie pas de renvoyer l'entier accepté (un int, pas une chaîne).")
