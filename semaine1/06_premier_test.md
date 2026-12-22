# Étape 6 : premier test des trois frameworks

**Ce que vous faites :** vous lancez une fois l'agent témoin avec chaque framework. **Pourquoi :** pour vérifier que toute la chaîne fonctionne (Ollama, modèle, framework, outil, mesure) avant d'investir du temps ailleurs.

## 6.1 Avant de lancer
- Ollama tourne (`ollama list` répond).
- Le terminal affiche `(.venv)`.
- `configs/` contient les 5 fichiers OPNsense (`config_A.xml` à `config_E.xml`). Sans fichier `truth/config_X.json`, `bench.py` ignore la configuration : pour ce premier test, créez au moins un `truth/config_A.json` provisoire (voir `truth/LISEZMOI.md`) ou lancez `python run_one.py langgraph single config_A.xml`, qui ne demande pas de réponse attendue.

## 6.2 Lancer
```
python bench.py langgraph single 1
python bench.py crewai single 1
python bench.py llamaindex single 1
```
Syntaxe : `python bench.py <framework> <variante> <nombre de répétitions>`. Ici `single` = un seul agent, `1` = une seule répétition (juste pour tester ; les vraies mesures en feront 3).
Chaque exécution peut durer de quelques dizaines de secondes à plusieurs minutes par configuration : le modèle tourne sur processeur.

## 6.3 Ce que fait `bench.py`
1. **Préchauffe** le modèle (petite requête pour le charger en mémoire ; sinon la première mesure serait faussée).
2. Pour chaque fichier de `configs/` : lance l'agent, chronomètre, récupère le rapport.
3. Lit le bloc JSON à la fin du rapport et le compare à `truth/`.
4. Écrit une ligne dans `results/mesures.csv` et le rapport complet dans `results/*.md`.

## 6.4 Lire une ligne de résultat
| Colonne | Signification |
|---|---|
| `duree_s` | temps de l'essai en secondes |
| `appels_outil` | combien de fois l'outil a été appelé |
| `bon_argument` | `True` si l'outil a reçu le bon nom de fichier |
| `json_valide` | `True` si le rapport finit par un JSON lisible |
| `precision` | parmi les erreurs annoncées, la part de vraies erreurs |
| `rappel` | parmi les vraies erreurs, la part retrouvée |
| `f1` | moyenne des deux (0 = rien, 1 = parfait) |
| `exception` | message si l'essai a planté (c'est une donnée, pas un échec de votre travail) |
Exemple : 4 vraies erreurs, l'agent en annonce 2 dont 2 justes. Précision = 2/2 = 1. Rappel = 2/4 = 0,5. F1 = 2×1×0,5/(1+0,5) ≈ 0,67.

## 6.5 Que faire des problèmes
- **Problème technique** (adresse Ollama, délai dépassé, paquet manquant) : corrigez-le et notez-le dans `journal.md`.
- **Mauvaise réponse du modèle** (n'appelle pas l'outil, JSON absent, règle inventée) : **ne changez pas le prompt pour un seul framework**. Notez l'échec avec la date et le texte exact. Si vous voulez améliorer le prompt, changez-le dans `audit_common.py` (il est partagé) et refaites les mesures pour les trois.
- Une erreur du type `urlopen error` au tout début : Ollama ne tourne pas.

## 6.6 Enregistrer
```
git add .
git commit -m "S1 : premiers tests des 3 frameworks"
git push
```

**Terminé quand :** les trois commandes ont produit chacune au moins une ligne dans `results/mesures.csv` (même si le modèle s'est trompé).
