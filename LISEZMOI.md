# Par où commencer

Ouvrez ce dossier dans VS Code (*Fichier > Ouvrir le dossier*). Ce document est la carte du projet.

## Comment travailler
1. Ouvrez le dossier de la semaine en cours : `semaine1/`, `semaine2/`, `semaine3/` ou `semaine4/`.
2. Lisez son `README.md` : ce que vous faites cette semaine, pourquoi, ce que vous aurez à la fin, la répartition à deux.
3. Suivez les fichiers numérotés **dans l'ordre**. Chacun explique ce que vous faites, pourquoi, les commandes exactes et que faire si ça échoue.
4. Terminez par `checklist.md` avant de passer à la semaine suivante.
5. Les modèles à remplir (état de l'art, protocole, résultats, script de démo…) sont dans `livrables/` de chaque semaine.

**Données :** deux jeux séparés : OPNsense (principal, `.xml`) et Cisco (pilote, `.cfg`). Lisez `JEUX_DE_DONNEES.md` puis `DONNEES_OPNSENSE.md` avant de commencer.

## Dossiers de ce projet
| Dossier ou fichier | Rôle |
|---|---|
| `semaine1/` à `semaine4/` | Les instructions, semaine par semaine |
| `configs/` | Les 5 configurations OPNsense (`config_A.xml` à `config_E.xml`) |
| `docs/` | La politique de sécurité de référence |
| `datasets/cisco/` | Jeu pilote : configurations, réponses, fiches RAG |
| `profils/` | Prompts, types d'erreurs et fiches attendues de chaque jeu |
| `truth/` | Les réponses attendues (à demander aux auteurs), jamais montrées au modèle |
| `corpus/` | Fiches de bonnes pratiques pour le RAG |
| `results/` | Résultats bruts des mesures (à garder dans Git) |
| `journal.md` | Votre journal de bord |
| `grille_manuelle.json` | Vos notes de 0 à 5 (semaine 4) |

## Le code (à ne pas modifier sans raison : il garantit l'équité)
| Fichier | Rôle |
|---|---|
| `audit_common.py` | Outil, politique, prompts, réglages communs aux 3 frameworks |
| `opnsense.py` | Extraction des éléments utiles d'un `config.xml` |
| `agent_*.py` | Agent unique : `agent_langgraph.py`, `agent_crewai.py`, `agent_llamaindex.py` |
| `multi_*.py` | Version à 3 agents (collecte, analyse, rapport) |
| `rag_llamaindex.py` | Version RAG |
| `bench.py` | Lance les mesures : `python bench.py <framework> <single\|multi\|rag> <répétitions> [--dataset cisco]` |
| `run_all.py` | Lance toutes les mesures |
| `grille.py` | Calcule le tableau et la grille notée |
| `analyse_echecs.py` | Classe les échecs |
| `supprimer_mesures.py` | Supprime une combinaison pour la refaire |
| `importer_verite.py` | Crée `truth/*.json` à partir du fichier de réponses des auteurs |
| `traces.py` | Montre les étapes d'un agent (traces et démo) |
| `Modelfile` | Définition du modèle `audit-model` |
| `requirements.txt` | Versions exactes des bibliothèques |

## Le site web (facultatif, très utile pour la démonstration)
Voir `README_WEB.md` : tableau de bord React + serveur FastAPI branchés sur le code ci-dessus. Il ne remplace pas `bench.py` pour les mesures officielles.

## Avant de mesurer
Lisez `PLAN_DE_MESURES.md` : quoi lancer, combien de temps, et ce qu'il faut figer.

## Journal des problèmes
`HISTORIQUE_DES_PROBLEMES.md` : tous les problèmes rencontrés, leurs solutions et les fichiers modifiés (utile pour le rapport).

## Règle d'or
Même modèle, mêmes réglages, mêmes prompts, mêmes configurations, même procédure pour les trois frameworks. Si vous changez l'un d'eux, vous refaites toutes les mesures.
