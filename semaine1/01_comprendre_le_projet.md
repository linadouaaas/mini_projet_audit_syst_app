# Étape 1 : comprendre le projet

**Ce que vous faites :** vous lisez, rien à installer. **Pourquoi :** si vous comprenez l'expérience, chaque commande des semaines suivantes aura un sens et vous saurez répondre au jury.

## La question à laquelle vous répondez
« Pour construire un système où plusieurs agents (programmes pilotés par un modèle de langage) auditent des configurations de pare-feu, quel framework d'orchestration choisir : LangGraph, CrewAI ou LlamaIndex ? »
Vous répondez par une **expérience** : le même petit agent est construit avec chaque framework, avec le même modèle, et vous mesurez.

## Les mots à connaître
- **LLM (modèle de langage)** : programme qui produit du texte. Ici il tourne sur votre machine.
- **Ollama** : logiciel qui télécharge et fait tourner des LLM en local, et expose une adresse (`http://localhost:11434`) que les frameworks appellent.
- **Agent** : un LLM qui peut décider d'appeler des outils, lire le résultat, puis continuer jusqu'à une réponse.
- **Outil** : une fonction Python que l'agent peut appeler. Ici : `decouper_regles`, qui lit un fichier de configuration et renvoie les règles numérotées.
- **Appel d'outils (tool calling / function calling)** : le modèle répond non pas par du texte mais par « appelle la fonction X avec l'argument Y ». Avec un petit modèle, il peut oublier d'appeler l'outil, inventer un argument ou produire une réponse mal formée. **C'est justement ce que vous devez noter.**
- **ReAct** : boucle « raisonner, agir (appeler un outil), observer, recommencer ». Votre agent unique suit cette logique.
- **Multi-agents** : plusieurs agents spécialisés. Ici : collecte (lit le fichier), analyse (cherche les erreurs), rapport (rédige).
- **RAG** : avant de répondre, le programme cherche des passages utiles dans un petit corpus de documents. Ici : des fiches de bonne pratique `BP-xx`.
- **Framework d'agents** : bibliothèque qui organise tout cela. LangGraph le fait avec un graphe d'états, CrewAI avec des équipes d'agents et des tâches, LlamaIndex avec des agents et des outils de recherche dans les documents.

## L'agent témoin
Entrée : le nom d'un fichier de configuration. Étapes : appeler l'outil, trouver les erreurs, rédiger un rapport qui se termine par un petit bloc JSON `{"erreurs": [{"type": "nat_incorrect", "element": "nat/rule", "gravite": "high"}]}`. Le JSON permet de **mesurer automatiquement** la justesse : on compare avec la bonne réponse (`truth/`).

## Le schéma de l'expérience
```
configs/*.xml  ->  agent (LangGraph | CrewAI | LlamaIndex)  ->  rapport + JSON
                         |                                          |
                  modèle Ollama (le même)                   comparaison avec truth/*.json
                                                                    |
                                                         results/mesures.csv  ->  grille.py
```

## Ce que vous mesurez
| Mesure | Comment |
|---|---|
| Justesse du rapport | précision, rappel et F1 contre `truth/` |
| Appel d'outils fiable | l'outil a-t-il été appelé avec le bon nom de fichier ? |
| Temps d'exécution | secondes par essai, après préchauffage du modèle |
| Lignes de code | lignes utiles de chaque implémentation |
| Multi-agents, RAG, traces, prise en main | notes de 0 à 5, justifiées par des faits |
Chaque essai est répété 3 fois : un modèle peut répondre différemment d'une fois sur l'autre, et une seule mesure ne prouve rien.

## Pourquoi « même modèle, mêmes réglages » ?
Si CrewAI tournait avec un modèle différent de LangGraph, vous ne sauriez pas si la différence vient du framework ou du modèle. D'où le fichier `Modelfile` (une seule définition du modèle), la température 0, la graine fixe, et le même prompt.

## Auto-test (répondez à l'oral avant de continuer)
1. Quelle est la différence entre un LLM et un agent ?
2. Pourquoi le JSON à la fin du rapport ?
3. Pourquoi 3 répétitions ?
4. Pourquoi noter les échecs d'appel d'outil plutôt que les corriger ?
