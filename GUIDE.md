# Guide pas à pas
Le détail de chaque semaine est dans les dossiers `semaine1/` à `semaine4/` (commencer par le `README.md` de chaque dossier). Ce fichier en donne la vue d'ensemble.

## 0. Logiciels
| Besoin | Outil |
|---|---|
| Écrire et lancer le code | **VS Code** + extensions « Python » et « GitLens » (le terminal intégré suffit) |
| Python | 3.11 ou 3.12 (CrewAI n'accepte pas encore toutes les versions récentes) |
| Modèles locaux | **Ollama** |
| Versions du code | **Git** + dépôt GitHub ou GitLab partagé avec l'encadrant |
| Rapport | Word ou LibreOffice (ou Overleaf si vous préférez LaTeX) |
| Schémas | draw.io (diagrams.net) |
| Diaporama | PowerPoint |

Dans VS Code : *Fichier > Ouvrir le dossier* `audit-agents`, puis *Terminal > Nouveau terminal*.
Choisir l'interpréteur : Ctrl+Maj+P > « Python: Select Interpreter » > celui de `.venv`.

## Semaine 1 (17 au 23 décembre) : installation et agent témoin
1. Installer Python, Git, VS Code, Ollama.
2. `git init`, premier commit, créer le dépôt distant, ajouter l'encadrant.
3. `ollama pull qwen3.5:9b` et `ollama pull nomic-embed-text`
4. `ollama create audit-model -f Modelfile`
5. `python -m venv .venv`, activer (Linux/Mac : `. .venv/bin/activate`, Windows : `.venv\Scripts\activate`), `pip install -r requirements.txt`
6. `python bench.py langgraph single 1`, puis `crewai`, puis `llamaindex`. Si ça marche, commit.
7. Récupérer les 5 configurations et leurs erreurs attendues. Les mettre dans `configs/` (`config_A.xml`…) et `truth/` (`config_A.json`…). Si le format n'est pas Cisco, adapter `decouper_regles` et les types d'erreurs, **de la même façon pour tous les frameworks** (le code de l'outil est dans `audit_common.py`).
8. Écrire l'état de l'art (1 à 2 pages) et tenir un journal : date, durée, problème, solution.

## Semaine 2 (24 au 30 décembre) : LangGraph et CrewAI
1. Mesurer le mono-agent : `python bench.py langgraph single 3` et `crewai single 3`.
2. Lire `multi_langgraph.py` et `multi_crewai.py` ligne par ligne. Vous devez pouvoir les expliquer.
3. Mesurer : `python bench.py langgraph multi 3` et `crewai multi 3`.
4. Ouvrir les rapports dans `results/*.md`, regarder les erreurs de fond (règles inventées, mauvais numéro de ligne).
5. Noter chaque échec d'appel d'outil (colonne `bon_argument`, colonne `exception`) : c'est un résultat.
6. Commit de `results/` après chaque mesure.

## Semaine 3 (31 décembre au 6 janvier) : LlamaIndex, RAG, mesures complètes
1. Mesurer LlamaIndex : `single`, `multi`, puis `rag`. Le multi-agents LlamaIndex fonctionne par passage de main (handoff) : un petit modèle oublie souvent de la faire. Notez-le.
2. Compléter `corpus/` si besoin (une fiche = un fichier `BP-xx.md`). `bp_ok` mesure si la bonne fiche est citée.
3. Réserver un créneau sur la station et lancer `python run_all.py 3`. Compter plusieurs heures sur CPU. Pendant ce temps, personne d'autre ne charge un gros modèle.
4. Vérifier que le CSV contient bien 3 répétitions par cas, pour les 3 frameworks.

## Semaine 4 (7 au 13 janvier) : grille, rapport, démo, soutenance
1. Remplir `grille_manuelle.json` (prise en main, multi-agents, support RAG, traces) en vous appuyant sur votre journal. Justifier chaque note par un fait.
   - Traces : regarder ce que chaque framework montre sans effort (messages, appels d'outils, durée, jetons, outil externe de suivi). Mettre la même grille pour les trois.
2. `python grille.py` : le tableau et le total sont dans `results/synthese.md`. Ajuster les poids avec l'encadrant **avant** de voir les résultats.
3. Choisir le framework du PFE et justifier avec les chiffres, y compris si le gagnant n'est pas le plus rapide.
4. Démo : même audit lancé avec deux frameworks (`python bench.py x single 1` sur une seule configuration). Préparer une vidéo de secours.

### Plan du rapport (15 à 25 pages)
1. Introduction et lien avec le PFE (1 p.)
2. État de l'art : agents LLM, ReAct, multi-agents, RAG, les trois frameworks (4 à 5 p.)
3. Agent témoin et protocole : agent, outil, modèle, Modelfile, jeu de configurations, métriques, répétitions (3 p.)
4. Implémentations : une section par framework, extraits courts de code (4 p.)
5. Résultats : tableaux, échecs d'appel d'outil, RAG (4 à 5 p.)
6. Grille comparative et choix pour le PFE (2 p.)
7. Limites et conclusion (1 à 2 p.). Limites à citer : petit modèle, peu de configurations, CrewAI ajoute son propre texte au prompt, le passage d'information entre agents n'est pas identique dans les trois frameworks.
Annexes : versions logicielles, résultats bruts.

### Plan du diaporama (15 minutes, environ 12 diapositives)
1 titre ; 2 contexte et PFE ; 3 objectif ; 4 agent témoin (schéma) ; 5 protocole ; 6 les 3 frameworks ; 7 code comparé ; 8 résultats justesse et temps ; 9 fiabilité des appels d'outils ; 10 multi-agents et RAG ; 11 grille notée ; 12 choix pour le PFE et limites. Une démo de 2 minutes maximum.

### Questions probables du jury
- Pourquoi ce modèle ? Que se passerait-il avec un modèle plus gros ?
- Comment avez-vous garanti que les trois frameworks sont comparés équitablement ?
- Pourquoi les appels d'outils échouent-ils ? Comment les réduire ?
- Les résultats sont-ils significatifs avec 3 répétitions ?
- Pourquoi avoir choisi ce framework pour le PFE ?
