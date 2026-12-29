# Synthèse des mesures

| Framework | Variante | Essais | F1 moyen | Appel d'outil OK | JSON valide | Exceptions | Durée médiane (s) | Lignes de code |
|---|---|---|---|---|---|---|---|---|
| crewai | multi | 15 | 0.80 | 100% | 100% | 0% | 534 | 21 |
| crewai | single | 15 | 0.80 | 100% | 100% | 0% | 206 | 16 |
| langgraph | multi | 15 | 0.60 | 100% | 100% | 0% | 664 | 31 |
| langgraph | single | 15 | 0.80 | 100% | 80% | 0% | 295 | 11 |

# Grille notée (0 à 5)

| Critère | Poids | langgraph | crewai | llamaindex |
|---|---|---|---|---|
| justesse | 25 % | 3.5 | 4.0 | ? |
| outils | 20 % | 5.0 | 5.0 | ? |
| multi_agents | 15 % | ? | ? | ? |
| temps | 10 % | 3.9 | 5.0 | ? |
| traces | 10 % | ? | ? | ? |
| support_rag | 10 % | ? | ? | ? |
| prise_en_main | 5 % | ? | ? | ? |
| lignes | 5 % | 4.4 | 5.0 | ? |
| **Total /100** | | **50** (incomplet) | **55** (incomplet) | **0** (incomplet) |
