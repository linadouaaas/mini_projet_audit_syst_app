# Étape 4 : observer les traces

**Ce que vous faites :** vous regardez comment chaque framework permet de suivre les étapes d'un agent. **Pourquoi :** « suivi des étapes (traces) » est un critère de la grille, et pour un audit de sécurité on veut pouvoir expliquer pourquoi l'agent a conclu quelque chose.

## 4.1 Lancer
```
python traces.py langgraph
python traces.py crewai
```
(`llamaindex` en semaine 3.)
- **LangGraph** : chaque étape s'affiche (le modèle demande l'outil, l'outil répond, le modèle rédige), avec les arguments.
- **CrewAI** : un affichage détaillé et coloré (équipe, tâche, agent, outil utilisé).

## 4.2 Remplir ce tableau pour chaque framework (dans le journal)
| Question | LangGraph | CrewAI |
|---|---|---|
| Voit-on chaque appel d'outil et ses arguments ? | | |
| Voit-on le résultat renvoyé par l'outil ? | | |
| Voit-on la durée de chaque étape ? | | |
| Voit-on les jetons consommés ? | | |
| Faut-il écrire du code pour obtenir la trace ? | | |
| Peut-on enregistrer la trace dans un fichier ? | | |
| Existe-t-il un outil externe de suivi (à vérifier dans la doc) ? | | |
Répondre par oui, non ou « avec effort », et dire comment vous l'avez vu. Ne cochez pas sans avoir essayé.

## 4.3 Trace du multi-agents
`traces.py` montre l'agent unique. Pour le multi-agents, ajoutez `verbose=True` temporairement dans une copie de `multi_crewai.py` pour voir la circulation entre agents. Pour LangGraph, comparez avec `stream_mode="updates"` sur le graphe compilé. Ne modifiez pas les fichiers de mesure : travaillez sur une copie.

## 4.4 Note de 0 à 5 (provisoire)
Barème utilisé en semaine 4 : 0 = rien d'exploitable ; 2 = les messages bruts sont visibles mais difficiles à lire ; 3 = lisible par défaut ; 4 = lisible et enregistrable ; 5 = en plus un outil de suivi complet avec durées et jetons. Écrivez la note provisoire et le fait qui la justifie.
