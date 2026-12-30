"""Enregistre la copie de l'élève dans exercices/<ID>.py, puis lance verifier.py.

Utilisation, depuis la racine du dépôt :
    python .claude/skills/code/scripts/enregistrer.py A3 copie.py
"""

import ast
import pathlib
import subprocess
import sys

RACINE = pathlib.Path(__file__).resolve().parents[4]

if len(sys.argv) != 3:
    sys.exit("Utilisation : enregistrer.py <ID> <fichier de la copie>")
ID = sys.argv[1].upper()
cible = RACINE / "exercices" / f"{ID}.py"
if not cible.exists():
    sys.exit(f"Exercice inconnu : {ID}")
copie = pathlib.Path(sys.argv[2]).read_text(encoding="utf-8").strip("\n")

# L'énoncé est la première docstring : on garde tout jusqu'à sa dernière ligne.
# On la repère au texte, car une copie précédente peut contenir une erreur de syntaxe.
texte = cible.read_text(encoding="utf-8")
fin = texte.index('"""', 3) + 3
ast.parse(texte[:fin])
if ID == "E4" and "import sys" not in copie:
    copie = 'import sys\n\nsys.path.append(".")  # permet de trouver pixel_art.py, ne pas modifier\n' + copie
cible.write_text(texte[:fin] + "\n\n" + copie + "\n", encoding="utf-8")
sys.exit(subprocess.run([sys.executable, str(RACINE / "verifier.py"), ID], cwd=RACINE).returncode)
