# Plan de mesures : que lancer, sur quoi, combien de fois

## Réponse courte
**Oui : tous les frameworks, toutes les variantes, sur les 5 configurations, 3 fois chacun, avec le même modèle.** C'est le protocole du sujet (« même protocole de test pour toutes les solutions, mesures répétées au moins 3 fois »). On ne choisit pas les configurations qui « marchent » : cela fausserait la comparaison.

## Ce qui est fixé et ce qui varie
| Fixé (identique partout) | Varie (ce que vous comparez) |
|---|---|
| Le modèle `audit-model` (un seul), ses réglages, les prompts, l'outil, les 5 configurations, le nombre de répétitions | Le framework (LangGraph, CrewAI, LlamaIndex) et la variante (agent unique, multi-agents, RAG) |
Un second modèle plus gros est une **expérience facultative en plus** (semaine 3, étape 5), sur l'agent unique seulement, dans un dossier de résultats séparé.

## Le nombre d'exécutions
| Combinaison | Exécutions | Durée estimée (d'après vos essais) |
|---|---|---|
| 3 frameworks × agent unique × 5 configurations × 3 répétitions | 45 | ≈ 2 h 15 (2 à 3 min chacune) |
| 3 frameworks × multi-agents × 5 × 3 | 45 | ≈ 5 h 15 (≈ 7 min chacune) |
| LlamaIndex × RAG × 5 × 3 | 15 | ≈ 1 h (à confirmer) |
| **Total** | **105** | **≈ 8 à 9 heures** |
Les durées viennent de vos essais sur votre ordinateur ; sur la station du labo elles seront différentes. Mesurez la première série, puis recalculez.

## Comment les lancer (par séances)
Réservez des créneaux ; ne lancez **rien d'autre** de lourd pendant ce temps (pas d'audit de démonstration sur le site non plus).
1. Séance 1 : `python bench.py langgraph single 3`, `crewai single 3`, `llamaindex single 3`
2. Séance 2 : `python bench.py langgraph multi 3`, puis `crewai multi 3`, puis `llamaindex multi 3` (une commande par séance si besoin)
3. Séance 3 : `python bench.py llamaindex rag 3`
Ou tout d'un coup : `python run_all.py 3`.
Après chaque commande : `git add results && git commit -m "mesures <framework> <variante>" && git push`.

## Avant de lancer le vrai benchmark
- [ ] Les 5 fichiers `truth/` existent (`python importer_verite.py docs/reponses_auteurs.json`).
- [ ] Les prompts sont **figés** (version `opnsense-v3` dans la colonne `prompt_version`). Ne changez plus rien aux prompts, à l'outil ni au modèle pendant les mesures. Un changement = toutes les mesures à refaire.
- [ ] Vos essais faits à la main sur le site (`results/` vide, base SQLite) sont des **démonstrations** : ils n'entrent pas dans la grille.
- [ ] Le pilote Cisco (2 configurations) est fait ou décidé : voir `JEUX_DE_DONNEES.md`.

## Pourquoi un seul essai ne prouve rien
Avec 1 essai, un framework peut « réussir » par chance (c'est ce qui s'est passé avec le multi-agents sur `config_A` : correct une fois, alors que l'agent unique s'est trompé). Avec 5 configurations × 3 répétitions, vous voyez si le résultat est stable. Notez aussi la **variabilité** : une même configuration qui donne un bon résultat 1 fois sur 3 est un résultat, pas une anomalie.
