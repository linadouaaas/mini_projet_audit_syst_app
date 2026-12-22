# Étape 6 : la démonstration

**Ce que vous faites :** vous préparez le même audit lancé avec deux frameworks. **Pourquoi :** c'est un livrable (« démonstration du même audit lancé avec deux frameworks ») et 15 % de la note.

## 6.1 Choisir
1. **Une** configuration courte, avec 3 à 4 erreurs bien visibles.
2. Deux frameworks : celui que vous choisissez pour le PFE et celui qui contraste le plus (par exemple le plus court contre le plus contrôlable).

## 6.2 Lancer
Pour voir les étapes en direct (plus parlant que le chiffre) :
```
python traces.py langgraph config_A.xml
python traces.py crewai config_A.xml
```
(remplacer `config_A.xml` par votre fichier). `traces.py` ne mesure pas, il montre. `bench.py` n'est pas adapté à une démo : il traite tous les fichiers.

## 6.3 Avant la soutenance
1. Réchauffer le modèle : `ollama run audit-model "ok"`.
2. Fermer les autres applications.
3. Prévoir la durée : un essai peut prendre une à plusieurs minutes. Décidez à l'avance comment la remplir (explications pendant l'exécution, ou montrer le début en direct puis la fin enregistrée).
4. Tester le tout sur la machine de la soutenance.

## 6.4 Vidéo de secours
Enregistrer l'écran (Windows : Win+G ; Linux : OBS) pendant un audit complet avec chaque framework, avec voix. Garder la vidéo sur clé USB et dans le dépôt (ou un lien).

## 6.5 Plan B
Si le modèle ne répond pas : lancer la vidéo. Si l'appel d'outil échoue en direct : **c'est un résultat de votre étude**, dites-le calmement et montrez le chiffre correspondant.

## 6.6 Script de la démo (à écrire)
Modèle : `livrables/script_demo.md`.
