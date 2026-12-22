# Étape 2 : comprendre le code LangGraph

**Ce que vous faites :** vous lisez et vous expliquez, avec vos mots, les fichiers `audit_common.py`, `agent_langgraph.py` et `multi_langgraph.py`. **Pourquoi :** vous devez pouvoir défendre chaque ligne, et c'est cette lecture qui nourrit les notes « prise en main » et « multi-agents ».

## 2.1 `audit_common.py` : la partie commune
- `MODEL`, `BASE_URL`, `NUM_CTX`, `TIMEOUT` : réglages communs. Le délai de 1800 secondes est volontairement long : sur processeur, une réponse peut prendre des minutes.
- `decouper_regles(nom_fichier)` : l'outil. Il ouvre `configs/<nom_fichier>`, ignore les lignes vides et les commentaires, renvoie une liste JSON `{ligne, texte}`. Il ajoute le nom reçu à `TOOL_CALLS` : c'est ce qui permet à `bench.py` de savoir si l'outil a été appelé et avec quel argument.
- La **docstring** (texte entre guillemets sous `def`) n'est pas décorative : les frameworks la donnent au modèle comme description de l'outil. C'est ainsi que le modèle sait à quoi sert la fonction et quel argument fournir.
- `SYSTEM` : le prompt de l'agent unique. `COLLECTE`, `ANALYSE`, `RAPPORT` : les prompts des trois agents.
Question : pourquoi l'outil prend-il un **nom de fichier** et pas le contenu entier de la configuration ? (Réponse : un petit modèle recopie mal un long texte ; un nom court est plus fiable.)

## 2.2 `agent_langgraph.py` : l'agent unique
Ligne par ligne :
1. `ChatOllama(...)` : le modèle, avec les réglages. `reasoning=False` désactive le mode « réflexion » du modèle, pour que les trois frameworks fonctionnent pareil.
2. `create_agent(llm, tools=[decouper_regles], system_prompt=SYSTEM)` : fabrique un agent qui boucle « le modèle répond, éventuellement appelle l'outil, reçoit le résultat, répond encore » jusqu'à une réponse finale. Sous le capot, c'est un graphe LangGraph.
3. `agent.invoke({"messages": [("user", ...)]}, config={"recursion_limit": 10})` : lance l'agent. `recursion_limit` coupe une boucle infinie après 10 étapes.
4. `res["messages"][-1].text` : le dernier message, c'est le rapport.
Remarque pour votre rapport : l'agent unique tient en une dizaine de lignes utiles.

## 2.3 `multi_langgraph.py` : trois agents
LangGraph est un **graphe** : des nœuds (étapes) reliés par des arêtes (ordre).
1. `Etat` : l'état partagé (un dictionnaire typé) avec les champs `fichier`, `regles`, `erreurs`, `rapport`. Chaque nœud lit l'état et en renvoie une mise à jour.
2. `n_collecte` : un petit agent avec l'outil. Il récupère les règles et son texte final est enregistré dans `regles`.
3. `n_analyse` : un simple appel au modèle (sans outil) avec le prompt `ANALYSE`, qui lit `regles` et écrit `erreurs`.
4. `n_rapport` : idem, lit `erreurs`, écrit `rapport`.
5. `add_edge` : START, collecte, analyse, rapport, END. L'ordre est **fixé par le programme**, pas décidé par le modèle. Conséquence : fiable, mais rigide.
6. `compile().invoke(...)` : exécute le graphe.
Point à noter : ce que le modèle de collecte recopie dans sa réponse finale est ce que l'agent suivant verra. Une erreur de recopie se propage.

## 2.4 Exercice de compréhension (à faire à l'oral)
1. Dessiner sur papier le graphe du multi-agents.
2. Que se passe-t-il si le modèle ne rappelle jamais l'outil dans `n_collecte` ?
3. Où ajouteriez-vous une branche conditionnelle (par exemple « si aucune erreur, aller directement au rapport ») ? (Réponse : avec `add_conditional_edges`.)

## 2.5 Noter dans le journal
Temps passé à comprendre, ce qui était clair, ce qui était confus, nombre de lignes de code. Ce sont les faits pour la note « prise en main ».
