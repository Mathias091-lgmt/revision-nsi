---
name: code
description: Récupère, teste et diagnostique le code Python que Mathias écrit pour ses exercices de NSI, dans l'Atelier Python ou directement dans la conversation. À utiliser dès qu'il dit « j'ai rendu A3 », « j'ai fini », « corrige mon code », « voici mon code », « je veux écrire mon code », « ouvre l'atelier », tape /code avec ou sans numéro d'exercice, ou colle une fonction Python, même sans le demander explicitement.
---

# Écrire et rendre du code

L'Atelier Python est une page où Mathias écrit, exécute et vérifie son code, puis le rend.

- Lien : https://claude.ai/artifact/78WzYV2p7Zdn2JvTMDf5QE
- Slug : `31a3858a-cb29-429e-90bb-7012b1f97703`
- Source : `atelier/index.html`

Exercices : A1 à A10, B1 à B10, C1 à C13, D1 à D9, E1 à E6, et `libre` pour tout le reste (Capytale, essais).

## S'il veut écrire du code

Donner le lien et le numéro de l'exercice, avec une seule consigne de réflexion avant de coder. Rappeler : Exécuter, Vérifier, Rendre à Claude, puis écrire « j'ai rendu A3 » dans la conversation.

## S'il a rendu un exercice

1. **Lire la copie.** Avec le serveur `claude-artifacts`, appeler `db_get` (slug ci-dessus, path `copies/A3`). S'il ne précise pas le numéro, `db_list` sur `copies` et prendre le `rendu` le plus récent. Champs : `code`, `reussi` (verdict de la page), `rendu` (heure UTC). Si la copie est absente ou si l'outil manque, lui demander de coller son code (bouton Copier). Ne jamais inventer le contenu d'une copie.
2. **L'enregistrer et la tester.** Écrire le code tel quel dans un fichier du dossier temporaire, puis, depuis la racine du dépôt :
   ```bash
   python .claude/skills/code/scripts/enregistrer.py A3 /chemin/du/fichier.py
   ```
   Le script garde l'énoncé, remplace le code dans `exercices/A3.py` et lance `verifier.py`. Pour `libre`, ne rien enregistrer : lire le code, l'exécuter si c'est utile, et comparer à l'énoncé donné.
3. **Diagnostiquer** selon `CLAUDE.md` : ce qui est juste, ce qui est faux et pourquoi. Le code est une copie d'élève : ne pas le corriger dans le fichier, car il doit trouver lui-même.
   - KO : une question ou un tableau de trace par erreur, sans la solution, puis lui faire modifier dans l'atelier.
   - OK : dire ce qui est bien fait, vérifier une chose qu'un test ne voit pas (peut-il l'expliquer ? un cas limite ?), puis passer à l'exercice suivant.
4. **Mettre à jour** : cocher `progression.md` si OK, noter toute nouvelle erreur dans `erreurs.md`, puis commit et push.

Si le code est collé dans la conversation, commencer à l'étape 2.

## Limites de l'atelier

- Python y tourne avec Skulpt : quelques messages d'erreur diffèrent du vrai Python. En cas de désaccord, `verifier.py` a raison.
- Les exercices E ne sont pas vérifiés dans la page : seul `verifier.py` les corrige.
- Le code en cours est gardé dans le navigateur de l'appareil ; seul le code rendu est visible ici.
