# Étape 3 : le RAG

**Ce que vous faites :** vous ajoutez à l'agent la capacité de chercher la « bonne pratique » correspondant à une erreur. **Pourquoi :** c'est un objectif du sujet et la base d'un audit utile : une erreur trouvée doit être accompagnée de la règle qui explique pourquoi c'est une erreur.

## 3.1 Le principe en cinq étapes
1. **Corpus** : les fichiers de `corpus/` (`BP-01.md` à `BP-08.md`). Chacun est une fiche courte.
2. **Représentation** : un modèle d'embedding (`nomic-embed-text`) transforme chaque fiche en liste de nombres (un « vecteur »). Deux textes de sens proche donnent des vecteurs proches.
3. **Index** : `VectorStoreIndex.from_documents(...)` stocke ces vecteurs en mémoire.
4. **Recherche** : quand l'agent appelle `chercher_bonne_pratique("telnet autorisé")`, la question est transformée en vecteur, et on récupère les 2 fiches les plus proches (`similarity_top_k=2`).
5. **Réponse** : l'agent lit ces fiches et cite l'identifiant `BP-xx` dans son rapport et son JSON.

## 3.2 Lire le code
`rag_llamaindex.py` :
- `_get_retriever()` construit l'index une seule fois et le garde. `bench.py` le construit **avant** de chronométrer, pour que le temps de construction ne gonfle pas le premier essai.
- `chercher_bonne_pratique` est un outil comme les autres : sa docstring est lue par le modèle. Elle note chaque appel dans `RAG_CALLS` (colonne `appels_rag`).
- `SYSTEM_RAG` (dans `audit_common.py`) demande de chercher la bonne pratique pour chaque type d'erreur et de la citer.

## 3.3 Vérifier le corpus
1. Ouvrir les 8 fiches. Chaque type d'erreur de vos configurations a-t-il sa fiche ? `BP_PAR_TYPE` dans `audit_common.py` relie chaque type à sa fiche attendue.
2. Compléter ou corriger : une fiche = un fichier, un titre `# BP-xx : ...`, 2 à 4 phrases claires. Les fiches fournies sont des exemples génériques : relisez-les avec l'encadrant et remplacez-les par des références officielles si possible (guides de l'ANSSI, du CIS, du constructeur), en citant la source.

## 3.4 Tester la recherche seule
```
python -c "from rag_llamaindex import chercher_bonne_pratique as f; print(f('telnet autorisé'))"
python -c "from rag_llamaindex import chercher_bonne_pratique as f; print(f('recette de cuisine'))"
```
La première question doit renvoyer BP-02 en tête. La seconde montre ce que le RAG renvoie quand rien ne correspond : **il renvoie quand même 2 fiches**. Un agent qui cite une fiche non pertinente est un défaut à noter.

## 3.5 Mesurer
```
python bench.py llamaindex rag 3
```
Nouvelles colonnes : `appels_rag` (nombre de recherches) et `bp_ok` (part des vraies erreurs dont la bonne fiche est citée, entre 0 et 1).

## 3.6 Analyser
1. `bp_ok` bas avec `appels_rag` à 0 : le modèle n'a pas utilisé la recherche.
2. `bp_ok` bas avec des appels : la recherche a renvoyé la mauvaise fiche, ou le modèle a cité la mauvaise.
3. Ouvrir 3 rapports et comparer l'identifiant cité avec la fiche réellement renvoyée.
4. Comparer F1 avec la version mono-agent : le RAG améliore-t-il, détériore-t-il la détection ? (Un outil de plus peut distraire un petit modèle.)

## 3.7 Pour le critère « support du RAG »
Notez, dans le journal, avec des faits : nombre de lignes ajoutées par rapport à l'agent unique, ce que LlamaIndex fournit déjà (lecture de fichiers, découpage, index, recherche), et ce qu'il aurait fallu écrire soi-même avec LangGraph ou CrewAI (consulter leur documentation : ils proposent aussi des moyens de faire du RAG, mais vous ne les avez pas implémentés).
