# Synthèse des mesures

| Framework | Variante | Essais | F1 moyen | Appel d'outil OK | JSON valide | Exceptions | Durée médiane (s) | Lignes de code |
|---|---|---|---|---|---|---|---|---|
| crewai | multi | 15 | 0.60 | 100% | 100% | 0% | 404 | 21 |
| crewai | single | 20 | 0.70 | 100% | 100% | 0% | 175 | 16 |
| langgraph | multi | 15 | 0.80 | 100% | 100% | 0% | 375 | 31 |
| langgraph | single | 20 | 0.80 | 100% | 100% | 0% | 164 | 11 |
| llamaindex | multi | 15 | 0.00 | 100% | 0% | 0% | 268 | 19 |
| llamaindex | rag | 15 | 0.40 | 100% | 60% | 0% | 274 | 36 |
| llamaindex | single | 20 | 0.80 | 100% | 100% | 0% | 166 | 11 |

# Grille notée (0 à 5)

| Critère | Poids | langgraph | crewai | llamaindex |
|---|---|---|---|---|
| justesse | 25 % | 4.0 | 3.2 | 2.0 |
| outils | 20 % | 5.0 | 5.0 | 5.0 |
| multi_agents | 15 % | ? | ? | ? |
| temps | 10 % | 4.0 | 3.7 | 5.0 |
| traces | 10 % | ? | ? | ? |
| support_rag | 10 % | ? | ? | ? |
| prise_en_main | 5 % | ? | ? | ? |
| lignes | 5 % | 3.6 | 4.1 | 5.0 |
| **Total /100** | | **52** (incomplet) | **48** (incomplet) | **45** (incomplet) |
