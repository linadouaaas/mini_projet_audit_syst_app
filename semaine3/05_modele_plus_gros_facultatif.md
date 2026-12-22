# Étape 5 (facultative) : un modèle plus gros

**Ce que vous faites :** vous refaites les mesures mono-agent avec un modèle plus gros. **Pourquoi :** pour savoir si les échecs viennent du petit modèle ou des frameworks. C'est le genre de question que le jury pose, et la réponse change le choix pour le PFE. À ne faire que si vous avez un créneau : sinon, citez la question comme perspective.

## 5.1 Choisir le modèle
Avec l'encadrant, parmi les modèles à appel d'outils présents dans la bibliothèque Ollama et qui tiennent dans la mémoire de la station (128 Go de RAM). Sur processeur seul, un modèle de 27 à 35 milliards de paramètres sera nettement plus lent : prévoyez plusieurs fois la durée d'un essai du 9b.

## 5.2 Le créer sous un autre nom
Copier `Modelfile` en `Modelfile.gros`, remplacer la ligne `FROM` par le modèle choisi, puis :
```
ollama create audit-model-gros -f Modelfile.gros
```

## 5.3 Lancer dans un autre dossier de résultats
Linux / Mac :
```
AUDIT_MODEL=audit-model-gros RESULTS_DIR=results_gros python bench.py langgraph single 3
```
Windows (PowerShell) :
```
$env:AUDIT_MODEL="audit-model-gros"; $env:RESULTS_DIR="results_gros"; python bench.py langgraph single 3
```
Faire de même pour `crewai` et `llamaindex`. Les résultats vont dans `results_gros/`, **séparés** des premiers. Ne jamais mélanger les deux modèles dans le même CSV.

## 5.4 Lire
Comparer, pour chaque framework : F1, fiabilité d'appel d'outil, durée. Si l'écart entre frameworks diminue avec le gros modèle, une partie de ce que vous avez mesuré vient de la faiblesse du petit modèle.

## 5.5 Limites à écrire
Un seul gros modèle, une seule variante : indicatif seulement.
