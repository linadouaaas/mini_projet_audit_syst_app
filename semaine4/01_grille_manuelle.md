# Étape 1 : les notes manuelles

**Ce que vous faites :** vous remplissez `grille_manuelle.json` avec 4 notes de 0 à 5 par framework. **Pourquoi :** quatre critères ne se calculent pas : prise en main, multi-agents, support du RAG, traces. Pour que ce soit « mesuré et pas seulement jugé », chaque note doit reposer sur un **fait écrit dans le journal**, avec un barème fixé à l'avance.

## 1.1 Les barèmes (à valider avec l'encadrant avant de noter)
**Prise en main** (heures, erreurs, clarté de la documentation)
- 0 : impossible sans aide extérieure
- 1 : plus de 6 heures et plusieurs blocages
- 2 : 4 à 6 heures, documentation confuse ou changeante
- 3 : 2 à 4 heures, quelques erreurs sans gravité
- 4 : moins de 2 heures, exemples fonctionnels dans la documentation
- 5 : moins d'une heure, rien d'inattendu

**Multi-agents** (facilité à décrire la collaboration et fiabilité mesurée)
- 0 : impossible
- 1 : possible mais très lourd, résultats presque toujours en échec
- 2 : possible, échecs fréquents (plus de la moitié des essais)
- 3 : fonctionne, contrôle limité ou lourd
- 4 : fonctionne bien, contrôle clair de l'ordre et des données
- 5 : en plus, gestion d'erreurs et d'état souple

**Support du RAG**
- 0 : rien d'intégré, tout est à écrire
- 2 : quelques éléments (chargement ou recherche vectorielle)
- 3 : chaîne complète possible avec peu de code
- 4 : chaîne complète, bien documentée, intégrée aux agents
- 5 : en plus, choix de recherche, évaluation et suivi

**Traces**
- 0 : rien d'exploitable
- 2 : messages bruts difficiles à lire
- 3 : lisible par défaut
- 4 : lisible et enregistrable
- 5 : outil de suivi complet avec durées et jetons

## 1.2 Procédure
1. Relire `journal.md` : prise en main, tableaux de traces, observations sur les multi-agents.
2. Pour chaque framework et critère, **écrire d'abord le fait** (par exemple « 5 h 30 d'installation à cause d'un conflit de versions »), puis la note.
3. Compléter `grille_manuelle.json`, par exemple :
```json
"prise_en_main": {"langgraph": 4, "crewai": 3, "llamaindex": 3}
```
4. Chacune note **seule**, puis comparez. Si l'écart dépasse un point, retournez aux faits et décidez ensemble.
5. Pour le support RAG de LangGraph et CrewAI, appuyez-vous sur la documentation consultée et datée (vous n'avez implémenté le RAG qu'avec LlamaIndex) et écrivez-le dans le rapport.

## 1.3 Pièges
- Ne pas noter selon la sympathie ou l'habitude.
- Ne pas donner la même note à tous pour éviter de trancher.
- Ne pas modifier les barèmes après avoir vu les résultats.
