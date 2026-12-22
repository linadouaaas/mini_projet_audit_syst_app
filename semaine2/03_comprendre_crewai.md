# Étape 3 : comprendre le code CrewAI

**Ce que vous faites :** vous lisez `agent_crewai.py` et `multi_crewai.py`. **Pourquoi :** même raison que pour LangGraph, avec un autre modèle mental : CrewAI pense en **équipes**.

## 3.1 Les concepts
- **Agent** : un rôle (`role`), un but (`goal`), une histoire (`backstory`) et des outils.
- **Task** : un travail à faire, avec une description, un résultat attendu (`expected_output`) et l'agent responsable.
- **Crew** : l'équipe, qui enchaîne les tâches.

## 3.2 `agent_crewai.py` : l'agent unique
1. `LLM(model="ollama/audit-model", base_url=".../v1", ...)` : CrewAI parle à Ollama avec l'interface « compatible OpenAI » (adresse en `/v1`). C'est pour cela que le contexte est fixé dans le Modelfile. `reasoning_effort="none"` désactive la réflexion, comme pour les autres.
2. `tool(decouper_regles)` : transforme la fonction en outil CrewAI.
3. `Agent(role=..., backstory=SYSTEM, ...)` : le prompt partagé est placé dans `backstory`. `max_iter=5` limite le nombre de tours.
4. `Task(...)` puis `Crew(...).kickoff().raw` : lance et récupère le texte final.
**À noter pour votre rapport :** CrewAI enveloppe vos instructions dans son propre texte (il ajoute des consignes de format). Le modèle ne voit donc pas exactement le même prompt qu'avec les autres frameworks. C'est une **limite de comparaison** à écrire dans le rapport.

## 3.3 `multi_crewai.py` : trois agents
1. Trois `Agent` : collecte (avec l'outil), analyse, rapport.
2. Trois `Task`, chacune liée à son agent. `context=[t1]` signifie « donne-moi le résultat de la tâche précédente » : c'est ainsi que l'information circule.
3. `Process.sequential` : exécution dans l'ordre.
Différence avec LangGraph : ici vous **décrivez** des rôles et des tâches ; LangGraph vous fait **construire** le graphe. Moins de code, moins de contrôle.

## 3.4 Exercice de compréhension
1. Que se passe-t-il si on retire `context=[t1]` ?
2. Où est écrit l'ordre d'exécution ? (Dans `Process.sequential` et dans l'ordre de la liste `tasks`.)
3. Comparez le nombre de lignes avec LangGraph : lequel est plus court, et à quel prix ?

## 3.5 Noter dans le journal
Comme pour LangGraph : temps passé, clarté, lignes de code, surprises (par exemple l'encadré « mise à jour disponible » ou les avertissements sur le décompte de jetons).
