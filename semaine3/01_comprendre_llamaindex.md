# Étape 1 : comprendre le code LlamaIndex

**Ce que vous faites :** vous lisez `agent_llamaindex.py` et `multi_llamaindex.py` et vous regardez les traces. **Pourquoi :** même objectif que les semaines précédentes, avec un modèle mental à nouveau différent.

## 1.1 L'agent unique
1. `Ollama(model=..., context_window=NUM_CTX, request_timeout=TIMEOUT, thinking=False, additional_kwargs={"seed": 42})` : le modèle. Par défaut, LlamaIndex a un délai de 30 secondes et lit lui-même la taille de contexte maximale du modèle et l’envoie à Ollama (souvent bien plus grande que 8192, donc plus lente sur processeur) : un délai trop court et un contexte différent des autres frameworks. Les deux valeurs sont donc **fixées explicitement**.
2. `FunctionAgent(tools=[decouper_regles], llm=llm, system_prompt=SYSTEM)` : l'agent qui appelle les outils.
3. `await agent.run(question, max_iterations=5)` : exécution **asynchrone** (le mot `async`/`await` signifie que le programme peut faire autre chose pendant qu'il attend). `asyncio.run(...)` démarre cela depuis un programme normal. C'est un peu plus déroutant que les deux autres frameworks : à noter dans « prise en main ».

## 1.2 Le multi-agents
1. Trois `FunctionAgent` portant chacun un `name` et une `description`.
2. `can_handoff_to=["analyse"]` : l'agent collecte a le droit de passer la main à l'agent analyse.
3. `AgentWorkflow(agents=[...], root_agent="collecte")` : le système qui les fait collaborer.
**Différence essentielle avec les deux autres :** ici la transition n'est pas câblée par le programme (LangGraph) ni imposée par une liste de tâches (CrewAI). LlamaIndex donne aux agents un **outil de passation** (`handoff`) et **le modèle décide** de l'appeler ou non. Un petit modèle peut oublier : le travail s'arrête alors sans rapport complet. Si cela arrive, ce n'est pas un bug de votre code : c'est un résultat à documenter.
Autre différence : les agents partagent l'historique de la conversation, au lieu de recevoir seulement la réponse finale de l'agent précédent.

## 1.3 Les traces
```
python traces.py llamaindex
```
On voit des événements : entrée de l'agent, flux de texte, appel d'outil, résultat d'outil, sortie. Remplir la colonne LlamaIndex du tableau de la semaine 2 (étape 4.2) avec les mêmes questions et la même rigueur.

## 1.4 Prédiction
Avant de mesurer, notez dans le journal : « Je pense que le multi-agents LlamaIndex réussira X % du temps parce que… ». Comparer ensuite avec le résultat : cela montre au jury que vous raisonnez et ne faites pas que mesurer.
