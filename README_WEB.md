# Site web « Firewall AI Auditor » : guide pas à pas

Ce site est un tableau de bord React branché sur **votre code Python existant**. Il montre les configurations, les schémas des agents, lance de vrais audits avec Ollama (même si cela dure longtemps), affiche les étapes réelles en direct, garde un rapport par exécution et compare les frameworks.

## 1. Comment le site est relié à votre Python
```
Navigateur (React, port 5173)
      │  requêtes /api/...  +  flux d'événements en direct (SSE)
      ▼
Serveur FastAPI (backend/main.py, port 8000)
      │  file d'attente : UNE exécution à la fois  (backend/jobs.py)
      ▼
Sous-processus : python run_one.py <framework> <variante> <config>
      │  utilise exactement agent_*.py / multi_*.py / rag_llamaindex.py
      ▼
Ollama (audit-model)
```
- Quand vous cliquez sur **LANCER L'AUDIT**, le navigateur envoie la demande ; le serveur répond tout de suite avec un identifiant (`run_0001`) et met l'exécution en file d'attente.
- Un processus Python séparé lance l'agent. Chaque étape réelle (démarrage, appel d'outil, résultat de l'outil, agent suivant, erreur) est écrite sur sa sortie sous la forme `@@EVENT@@{json}`. Ces lignes sont lues par le serveur et enregistrées dans SQLite (`web_data/web.db`).
- Le navigateur reçoit ces événements en direct (Server-Sent Events) et allume les nœuds du schéma. **Aucun pourcentage inventé** : seulement des événements réels.
- À la fin, le rapport est comparé à `truth/` (précision, rappel, F1) comme dans `bench.py`.
- Les événements ne sont actifs que si la variable `AUDIT_EVENTS` est définie (par `run_one.py`). `bench.py` ne la définit pas : vos mesures officielles restent identiques.

**Deux sortes d'exécutions, à ne pas mélanger dans le rapport :**
| | Audit (page « Lancer un audit ») | Benchmark (page « Comparaison ») |
|---|---|---|
| But | Démonstration, exploration | Mesures officielles |
| Données | Une configuration | Toutes les configurations × répétitions |
| Où sont les résultats | Base SQLite | `results/mesures.csv` |
| Entre dans la grille | Non | Oui |

## 2. Installer (une seule fois)
1. **Node.js 22 LTS** : nodejs.org. Vérifier : `node --version` et `npm --version`.
2. Le projet Python de base doit déjà fonctionner (semaine 1). Dans le terminal à la racine du projet, avec `.venv` activé :
```
pip install -r requirements-web.txt
```
3. Installer le site :
```
cd frontend
npm install
cd ..
```

## 3. Lancer : mode développement (2 terminaux)
Dans VS Code, ouvrez deux terminaux (icône « + »).

**Terminal 1** (racine du projet, `.venv` activé) :
```
python -m uvicorn backend.main:app --port 8000
```
**Terminal 2** :
```
cd frontend
npm run dev
```
Ouvrir **http://localhost:5173**. Ollama doit tourner (`ollama list` répond).
(N'ajoutez pas `--reload` au serveur : un rechargement tuerait l'exécution en cours.)

## 4. Lancer : mode démonstration (une seule commande)
```
cd frontend
npm run build
cd ..
python -m uvicorn backend.main:app --port 8000
```
Ouvrir **http://localhost:8000**. Le serveur Python affiche aussi le site compilé : c'est le mode à utiliser le jour de la soutenance.

## 5. Utiliser le site
**Jeu de données** : le menu en haut de la barre de gauche choisit OPNsense ou Cisco ; tout (configurations, exécutions, comparaison, base RAG) suit ce choix. Voir `JEUX_DE_DONNEES.md`.

1. **Tableau de bord** : Ollama connecté ? modèle `audit-model` présent ? frameworks installés ? dernières exécutions. Si le voyant est rouge : `ollama serve`.
2. **Configurations pare-feu** : liste, contenu du fichier XML avec numéros de ligne, réponse attendue si elle existe, sortie de l'outil `decouper_regles` (les éléments utiles que reçoit l'agent). Formulaire d'ajout (nom en `.cfg`, fichier ou texte, vérité terrain facultative au format JSON).
3. **Architectures** : un schéma interactif par framework et par mode. Cliquer sur un nœud affiche son rôle, le fichier et la fonction Python, l'entrée et la sortie.
4. **Lancer un audit** : choisir configuration, mode, framework puis **LANCER L'AUDIT**. Le bouton « 3 frameworks » met trois exécutions en file, qui s'exécutent l'une après l'autre.
5. **Page d'une exécution** (`/runs/run_0001`) : schéma qui s'allume en direct, étapes réelles avec leur heure, fiches retrouvées (RAG), résultat (F1, appel d'outil, JSON), rapport complet, bouton **Annuler**. Vous pouvez fermer la page : l'exécution continue, et le rapport est toujours accessible dans **Rapports**.
6. **Rapports** : historique de toutes les exécutions.
7. **Comparaison** : graphiques construits depuis `results/mesures.csv` et bouton de lancement d'un benchmark (long : à faire pendant votre créneau).
8. **Base RAG** : fiches du corpus et test de recherche (ce que l'agent reçoit comme contexte).

## 6. Règles importantes
- Les exécutions sont **séquentielles** volontairement : deux modèles en parallèle sur le processeur fausseraient les durées.
- **Ne lancez pas d'audit de démonstration pendant un benchmark** : ils se partagent la file, mais surtout le processeur ; la durée du benchmark serait faussée si une démo tourne en même temps (la file l'évite, mais pas si vous lancez des commandes à la main dans un autre terminal).
- Les durées des audits du site incluent un préchauffage séparé : elles sont indicatives. Les chiffres officiels du rapport viennent du benchmark.
- Les fichiers ajoutés sont des **données** : ils sont écrits dans `configs/` après contrôle du nom, jamais exécutés.
- Les schémas sont décrits à la main dans `backend/architectures.py`, d'après vos fichiers Python. Si vous modifiez un agent, mettez le schéma à jour.

## 7. Arborescence ajoutée
| Fichier | Rôle |
|---|---|
| `run_one.py` | Lance un audit et publie les événements |
| `backend/main.py` | API et service du site compilé |
| `backend/jobs.py` | File d'attente, sous-processus, évaluation |
| `backend/db.py` | SQLite |
| `backend/architectures.py` | Données des schémas |
| `frontend/src/pages/*.jsx` | Les pages du site |
| `frontend/src/components/AgentGraph.jsx` | Schéma React Flow |
| `frontend/src/hooks.js` | Chargement des données et événements en direct |
| `frontend/src/api.js` | Tous les appels au serveur |
| `frontend/src/styles.css` | Apparence |

## 8. Problèmes fréquents
| Symptôme | Cause et solution |
|---|---|
| Bandeau rouge « le serveur Python ne répond pas » | Le terminal 1 n'est pas lancé, ou autre port : relancer uvicorn |
| Voyant « Ollama non joignable » | `ollama serve` |
| Modèle « ABSENT » | `ollama create audit-model -f Modelfile` |
| Exécution « Échec » avec `Connection refused` | Ollama arrêté pendant l'exécution |
| `npm install` échoue | Node trop ancien : installer Node 22 LTS |
| Page blanche en mode développement | Ouvrir la console du navigateur (F12) et lire l'erreur |
| Page `/runs/...` introuvable après un rafraîchissement | Normal en mode `npm run dev` seulement si le proxy est éteint ; en mode démonstration c'est géré |
| Port 8000 déjà utilisé | Fermer l'ancien serveur, ou `--port 8001` (et changer le proxy dans `frontend/vite.config.js`) |

## 9. Ce qui a été vérifié, et ce qui ne l'a pas été
Vérifié : le serveur et toutes ses routes, la file d'attente, l'annulation, les échecs, le flux d'événements, les 7 combinaisons framework/mode avec un faux Ollama ; la compilation du site et le rendu des 8 pages dans un DOM simulé.
**Non vérifié** : l'apparence dans un vrai navigateur, et le comportement avec un vrai modèle (durées, réponses). Au premier lancement, regardez l'écran et notez ce qui doit être corrigé.
