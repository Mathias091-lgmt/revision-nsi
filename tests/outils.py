"""Outils communs aux tests. Rien à modifier ici.

Chaque ligne d'un message d'échec commence par « >> » : verifier.py n'affiche que ces lignes.
"""

import ast
import contextlib
import copy
import importlib.util
import io
import pathlib
import sys
import traceback

import pytest

RACINE = pathlib.Path(__file__).resolve().parent.parent
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))


def echec(message):
    pytest.fail("\n" + "\n".join(">> " + ligne for ligne in message.split("\n")), pytrace=False)


def chemin(ID):
    return RACINE / "exercices" / f"{ID}.py"


def _erreur_python(ID, erreur, contexte):
    """Traduit une exception du code de l'élève en message lisible."""
    fichier = str(chemin(ID))
    ligne = None
    if isinstance(erreur, SyntaxError):
        ligne = erreur.lineno
    else:
        for bloc in traceback.extract_tb(erreur.__traceback__):
            if bloc.filename == fichier:
                ligne = bloc.lineno
    ou = f" à la ligne {ligne} de exercices/{ID}.py" if ligne else ""
    echec(f"{contexte}\n{type(erreur).__name__}{ou} : {erreur}")


def arbre(ID):
    try:
        return ast.parse(chemin(ID).read_text(encoding="utf-8"), str(chemin(ID)))
    except SyntaxError as erreur:
        _erreur_python(ID, erreur, "Python n'arrive pas à lire ton fichier.")


def charger(ID):
    """Exécute le fichier de l'élève et renvoie le module."""
    arbre(ID)
    spec = importlib.util.spec_from_file_location(f"exercice_{ID}", chemin(ID))
    module = importlib.util.module_from_spec(spec)
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            spec.loader.exec_module(module)
    except (EOFError, OSError):
        echec("Ton fichier appelle input() en dehors de la fonction : le test ne peut pas y répondre.")
    except Exception as erreur:
        _erreur_python(ID, erreur, "Ton fichier plante dès qu'on le lance.")
    return module


def _definition(ID, nom):
    for noeud in ast.walk(arbre(ID)):
        if isinstance(noeud, ast.FunctionDef) and noeud.name == nom:
            return noeud
    echec(f"Je ne trouve pas la fonction {nom} dans exercices/{ID}.py.")


def fonction(ID, nom):
    definition = _definition(ID, nom)
    if all(isinstance(instruction, ast.Pass) for instruction in definition.body):
        echec(f"La fonction {nom} est encore vide : à toi de jouer !")
    return getattr(charger(ID), nom)


def interdit(ID, *noms):
    """Refuse l'appel d'une fonction ou d'une méthode exclue par l'énoncé."""
    for noeud in ast.walk(arbre(ID)):
        if isinstance(noeud, ast.Call):
            appele = getattr(noeud.func, "id", getattr(noeud.func, "attr", None))
            if appele in noms:
                echec(f"Ligne {noeud.lineno} : l'énoncé interdit d'utiliser {appele}.")


def exige_comprehension(ID, nom):
    if not any(isinstance(n, ast.ListComp) for n in ast.walk(_definition(ID, nom))):
        echec("Le résultat est bon, mais l'énoncé demande une compréhension : [ ... for ... in ... ].")


def exige_une_ligne(ID, nom):
    if len(_definition(ID, nom).body) != 1:
        echec("Le résultat est bon, mais l'énoncé demande une seule ligne dans la fonction.\n"
              "Indice : une comparaison vaut déjà True ou False.")


def appeler(ID, nom, f, args):
    """Appelle f et renvoie (résultat, texte affiché)."""
    ecran = io.StringIO()
    appel = f"{nom}({', '.join(repr(a) for a in args)})"
    try:
        with contextlib.redirect_stdout(ecran):
            resultat = f(*copy.deepcopy(args))
    except Exception as erreur:
        _erreur_python(ID, erreur, f"L'appel {appel} plante.")
    return appel, resultat, ecran.getvalue()


def verifier_retour(ID, nom, cas, approx=False):
    """cas : liste de (arguments, résultat attendu, indice)."""
    f = fonction(ID, nom)
    for args, attendu, indice in cas:
        appel, obtenu, ecran = appeler(ID, nom, f, args)
        if obtenu is None:
            if ecran:
                echec(f"{appel} affiche un résultat mais ne le renvoie pas.\n"
                      "Indice : quelle est la différence entre print et return ? (erreur n° 9)")
            echec(f"{appel} renvoie None.\n"
                  "Indice : y a-t-il un return dans tous les cas ? As-tu écrit L = L.append(x) ?")
        if approx:
            juste = isinstance(obtenu, (int, float)) and abs(obtenu - attendu) < 1e-8
        else:
            juste = obtenu == attendu and isinstance(obtenu, bool) == isinstance(attendu, bool)
        if not juste:
            echec(f"{appel}\n  attendu : {attendu!r}\n  obtenu  : {obtenu!r}\nIndice : {indice}")


def verifier_affichage(ID, nom, cas):
    """cas : liste de (arguments, lignes attendues, indice). Les espaces en fin de ligne sont ignorés."""
    f = fonction(ID, nom)
    for args, attendu, indice in cas:
        appel, _, ecran = appeler(ID, nom, f, args)
        obtenu = [ligne.rstrip() for ligne in ecran.rstrip().split("\n")] if ecran.strip() else []
        if obtenu != attendu:
            montre = lambda lignes: "\n".join(f"    |{l}" for l in lignes) or "    (rien)"
            echec(f"{appel}\n  attendu à l'écran :\n{montre(attendu)}\n"
                  f"  obtenu :\n{montre(obtenu)}\nIndice : {indice}")


def verifier_grille(ID, attendue):
    """Compare la grille remplie par l'élève, sans donner la bonne réponse."""
    grille = getattr(charger(ID), "grille", None)
    try:
        grille = [list(ligne) for ligne in grille]
    except TypeError:
        echec("La variable grille doit rester une liste de 5 listes.")
    if len(grille) != 5 or any(len(ligne) != 5 for ligne in grille):
        echec("La grille doit garder 5 lignes de 5 nombres.")
    if not any(any(ligne) for ligne in grille):
        echec("La grille est encore vide : à toi de jouer !")
    if grille == attendue:
        return
    if grille == [[attendue[x][y] for x in range(5)] for y in range(5)]:
        echec("Les numéros sont bons, mais la grille est retournée.\n"
              "Indice : dans colorier(x, y), lequel est la colonne ? (erreur n° 5)")
    if grille == attendue[::-1]:
        echec("La grille est à l'envers. Indice : où se trouve la ligne 0 ?")
    cases = {(x, y) for y in range(5) for x in range(5) if grille[y][x]}
    bonnes = {(x, y) for y in range(5) for x in range(5) if attendue[y][x]}
    if cases == bonnes:
        echec("Les bonnes cases sont coloriées, mais l'ordre est faux.\n"
              "Indice : quelle boucle fait tous ses tours avant que l'autre avance ?")
    echec(f"{len(cases & bonnes)} case(s) bien placée(s) sur {len(bonnes)}, "
          f"et {len(cases - bonnes)} case(s) en trop.\n"
          "Indice : fais un tableau de trace avec les colonnes i, x, y, ordre.")
