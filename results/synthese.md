# Synthèse des mesures

| Framework | Variante | Essais | F1 moyen | Appel d'outil OK | JSON valide | Exceptions | Durée médiane (s) | Lignes de code |
|---|---|---|---|---|---|---|---|---|
| crewai | multi | 15 | 0.60 | 100% | 100% | 0% | 404 | 21 |
| crewai | single | 20 | 0.70 | 100% | 100% | 0% | 175 | 16 |
| langgraph | multi | 15 | 0.80 | 100% | 100% | 0% | 375 | 31 |
| langgraph | single | 20 | 0.80 | 100% | 100% | 0% | 164 | 11 |
| llamaindex | single | 5 | 0.80 | 100% | 100% | 0% | 169 | 11 |

# Grille notée (0 à 5)

| Critère | Poids | langgraph | crewai | llamaindex |
|---|---|---|---|---|
| justesse | 25 % | 4.0 | 3.2 | 4.0 |
| outils | 20 % | 5.0 | 5.0 | 5.0 |
| multi_agents | 15 % | ? | ? | ? |
| temps | 10 % | 3.1 | 2.9 | 5.0 |
| traces | 10 % | ? | ? | ? |
| support_rag | 10 % | ? | ? | ? |
| prise_en_main | 5 % | ? | ? | ? |
| lignes | 5 % | 2.6 | 3.0 | 5.0 |
| **Total /100** | | **49** (incomplet) | **45** (incomplet) | **55** (incomplet) |
