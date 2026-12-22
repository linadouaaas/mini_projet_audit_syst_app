# Étape 2 : mesurer LlamaIndex

**Ce que vous faites :** deux séries de mesures, même protocole que la semaine 2. **Pourquoi :** les trois frameworks doivent être traités à l'identique.

## 2.1 Rappel des règles
Une seule mesure à la fois ; rien de lourd en parallèle ; ne rien modifier dans le code partagé ; ordinateur éveillé ; commit après chaque série.

## 2.2 Commandes
```
python bench.py llamaindex single 3
python bench.py llamaindex multi 3
```
Puis :
```
git add results
git commit -m "S3 : mesures llamaindex (single, multi)"
git push
```

## 2.3 Si le multi-agents ne marche presque jamais
Regarder les rapports `.md` du multi-agents : le texte s'arrête-t-il après l'agent collecte ? Si oui, le passage de main n'a pas eu lieu. Trois choix, dans l'ordre de préférence :
1. **Garder le résultat tel quel** et le décrire : c'est une information utile pour le choix du PFE.
2. **Changer le prompt pour les trois frameworks** (dans `audit_common.py`) et refaire **toutes** les mesures multi-agents. Cela coûte du temps de calcul : à décider avec l'encadrant.
3. Ne **jamais** corriger seulement LlamaIndex : cela rend la comparaison injuste, et le jury le verra.

## 2.4 Les exceptions
Une exception « délai dépassé » (`timeout`) peut signifier que le modèle a tourné en boucle. Notez le message complet, le framework et la configuration.

**Terminé quand :** `python grille.py` montre `llamaindex single` et `llamaindex multi` avec le bon nombre d'essais.
