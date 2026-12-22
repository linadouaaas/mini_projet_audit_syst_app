# Étape 2 : calculer la grille et la vérifier

**Ce que vous faites :** vous générez le tableau final. **Pourquoi :** il fait le lien entre vos mesures et votre décision.

## 2.1 Lancer
```
python grille.py
```
Ouvrir `results/synthese.md`. Le total ne doit plus être marqué « incomplet ».

## 2.2 Comprendre le calcul
Chaque critère est noté de 0 à 5, puis pondéré (`POIDS` dans `grille.py`, total 100) :
| Critère | Poids | D'où vient la note |
|---|---|---|
| justesse | 25 | 5 × F1 moyen (mono et multi) |
| outils | 20 | 5 × part d'essais avec appel d'outil correct |
| multi_agents | 15 | note manuelle |
| temps | 10 | 5 × (durée du plus rapide) / (durée du framework) |
| traces | 10 | note manuelle |
| support_rag | 10 | note manuelle |
| prise_en_main | 5 | note manuelle |
| lignes | 5 | 5 × (lignes du plus court) / (lignes du framework) |
Exemple : un framework à 3,5 en justesse apporte 3,5 × 25 / 5 = 17,5 points.

## 2.3 Vérifier
1. Refaire un calcul à la main pour un critère et comparer avec le tableau.
2. Les poids sont ceux validés par l'encadrant. Si vous voulez les changer, **faites-le avant de regarder le total**, et justifiez-le.
3. **Test de robustesse** : changez les poids de ±10 points (par exemple plus de poids sur le temps) et regardez si le gagnant change. Si oui, dites-le : le choix dépend de ce qui compte pour votre PFE.
4. Copier le tableau dans le rapport.

## 2.4 Limites à reconnaître
- La note « temps » dépend du modèle utilisé et de la machine.
- La note « lignes » dépend de votre style de code.
- Trois répétitions, peu de configurations.
