# Étude comparative : LangGraph, CrewAI, LlamaIndex

## Agent témoin (version mono-agent)
- Entrée : le nom d'un fichier de configuration (sauvegarde OPNsense `config.xml`).
- Outil unique : `decouper_regles` (découpe seulement, ne détecte rien).
- Sortie : rapport court + JSON `{"erreurs": [{"type", "element", "menu", "gravite"}]}`.
- Types d'erreurs (7) : voir `audit_common.py` (`TYPES`) et `DONNEES_OPNSENSE.md`.
- Chaque configuration contient exactement une erreur par rapport à la politique `docs/policy_opnsense.txt`.

## Installation (semaine 1)
1. Installer Ollama, puis `ollama pull qwen3.5:9b`
2. `ollama create audit-model -f Modelfile`
3. (rappel : `ollama pull nomic-embed-text` pour le RAG)
3. `python3 -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt`
4. `python bench.py langgraph single 1` pour tester (variantes : `single`, `multi`, `rag`), puis `python run_all.py 3` pour tout mesurer
5. `python grille.py` produit `results/synthese.md`

## Protocole
- Même modèle, même Modelfile, même prompt, même outil. Raisonnement désactivé partout.
- CrewAI passe par l'API `/v1`, qui ne transmet pas num_ctx : le Modelfile le fixe.
- CrewAI ajoute son propre texte autour du prompt : à signaler comme limite.
- Les 3 versions utilisent l'appel d'outils natif (boucle de type ReAct, sans le format texte "Thought/Action").
- Un appel de préchauffage avant les mesures (chargement du modèle), à ne pas compter.
- Au moins 3 répétitions ; noter la version d'Ollama et l'empreinte du modèle (`ollama list`).
- Garder `results/` dans Git, échecs compris.

## Grille (poids proposés, à valider avec l'encadrant)
| Critère | Mesure | Poids |
|---|---|---|
| Justesse du rapport | F1 moyen | 25 % |
| Appel d'outils fiable | % d'essais avec appel et bon argument | 20 % |
| Multi-agents | F1, durée, lignes ajoutées | 15 % |
| Temps d'exécution | durée médiane | 10 % |
| Traces | étapes visibles (messages, outils, tokens) | 10 % |
| Support RAG | lignes ajoutées, bonne règle retrouvée | 10 % |
| Prise en main | heures jusqu'au premier agent, erreurs rencontrées | 5 % |
| Lignes de code | `cloc agent_*.py` | 5 % |

## Semaine 1 (17 au 23 décembre)
- [ ] Demander au binôme pare-feux le format des 5 configurations et la vérité terrain (ligne + type)
- [ ] Installer Ollama et les frameworks ; lancer `bench.py` sur les 3
- [ ] Noter dès maintenant le temps passé et les problèmes (critère « prise en main »)
- [ ] État de l'art : 1 à 2 pages (modèle d'orchestration, outils, multi-agents, RAG, traces)

## Suite
Voir `LISEZMOI.md` puis les dossiers `semaine1/` à `semaine4/`.
