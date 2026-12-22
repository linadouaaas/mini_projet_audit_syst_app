# Étape 7 : rédiger deux sections du rapport

**Ce que vous faites :** vous écrivez maintenant ce que vous venez de faire, pendant que c'est frais. **Pourquoi :** rédiger en fin de projet fait oublier les détails, et la section « protocole » pèse dans les 40 % de la note de rigueur.

## 7.1 Section « Agent témoin et protocole » (3 pages)
Modèle : `livrables/protocole_modele.md`. À couvrir :
1. L'agent témoin (entrée, outil, sortie) avec un schéma draw.io.
2. Le modèle : nom, version d'Ollama, `Modelfile`, justification des réglages.
3. Le jeu de configurations : combien, quel format, comment les erreurs ont été définies.
4. Les métriques : définition de précision, rappel, F1, appel d'outil fiable, durée, lignes de code.
5. Le protocole : préchauffage, 3 répétitions, une mesure à la fois, résultats bruts dans Git.
6. Les limites déjà connues (CrewAI modifie le prompt ; passage d'information différent entre agents).

## 7.2 Section « Implémentations » (2 pages pour cette semaine)
Modèle : `livrables/implementations_modele.md`. Pour LangGraph et CrewAI :
- le schéma de l'architecture mono et multi-agents ;
- un extrait de code **court** (10 lignes maximum) qui montre l'idée ;
- le nombre de lignes ;
- vos observations de prise en main, avec les faits notés dans le journal.

## 7.3 Règles d'écriture
- Chaque affirmation chiffrée renvoie à un fichier de `results/`.
- Phrases courtes, vocabulaire du cours.
- Les noms de commandes et de fichiers en police à largeur fixe.
- Une figure ou un tableau = une phrase qui dit quoi y regarder.

## 7.4 Répartition
Lina Douaa écrit la partie LangGraph, Sara la partie CrewAI ; le protocole est écrit à deux. Relecture croisée avant de commiter.
