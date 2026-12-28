"""Vérifie un exercice : python verifier.py C4

Répond OK ou KO avec un indice, sans donner la solution.
"""

import os
import pathlib
import subprocess
import sys

RACINE = pathlib.Path(__file__).resolve().parent
DUREE_MAX = 15  # secondes : au-delà, c'est sûrement une boucle infinie


def verifier(ID):
    test = RACINE / "tests" / f"test_{ID}.py"
    if not test.exists():
        print(f"Exercice inconnu : {ID}. Exemples valables : A1, B10, C4, D9, E6.")
        return False
    commande = [sys.executable, "-B", "-m", "pytest", str(test), "-x", "-q", "-p", "no:cacheprovider"]
    try:
        resultat = subprocess.run(
            commande, cwd=RACINE, stdin=subprocess.DEVNULL, capture_output=True,
            text=True, encoding="utf-8", timeout=DUREE_MAX,
            env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        )
    except subprocess.TimeoutExpired:
        print(f"KO  {ID}")
        print("   Le programme ne s'arrête pas : probablement une boucle infinie.")
        print("   Indice : dans ton while, quelle variable change à chaque tour ?")
        return False
    if resultat.returncode == 0:
        print(f"OK  {ID}")
        return True
    if "No module named pytest" in resultat.stderr:
        print("Il manque pytest. Installe-le avec : python -m pip install pytest")
        return False
    print(f"KO  {ID}")
    lignes = [l[3:] for l in resultat.stdout.split("\n") if l.startswith(">> ")]
    if lignes:
        for ligne in lignes:
            print("   " + ligne)
    else:
        print("   Erreur inattendue du test (pas forcément ta faute) : montre ceci à Claude.")
        print(resultat.stdout[-1500:] + resultat.stderr[-1500:])
    return False


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Utilisation : python verifier.py C4")
        sys.exit(2)
    sys.exit(0 if verifier(sys.argv[1].upper()) else 1)
