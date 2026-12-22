# Étape 6 : analyser les résultats

**Ce que vous faites :** vous transformez des lignes de CSV en constats. **Pourquoi :** une mesure sans interprétation n'a pas de valeur ; le jury note aussi votre capacité à expliquer pourquoi.

## 6.1 Le tableau automatique
```
python grille.py
```
Ouvrir `results/synthese.md` : F1 moyen, part d'appels d'outil réussis, JSON valides, exceptions, durée médiane, lignes de code, par combinaison. (La « durée médiane » est préférée à la moyenne : un seul essai bloqué ne fausse pas le chiffre.)

## 6.2 Les échecs
```
python analyse_echecs.py
```
Ce script classe chaque essai raté :
| Type d'échec | Ce que ça veut dire |
|---|---|
| outil jamais appelé | le modèle a répondu sans lire le fichier : il invente |
| outil appelé avec un mauvais fichier | argument faux (nom inventé ou modifié) |
| JSON final absent ou invalide | le rapport ne peut pas être évalué automatiquement |
| JSON valide mais F1 < 0,5 | l'agent a travaillé mais s'est beaucoup trompé |
| exception | plantage ou délai dépassé |
**Ces échecs sont un résultat de l'étude**, pas une faute de votre part. Copiez le tableau tel quel dans le rapport.

## 6.3 Lire les rapports à la main
Choisir 3 essais : un bon (F1 haut), un moyen, un mauvais. Pour chacun, ouvrir le fichier `.md` correspondant et noter :
- L'agent a-t-il inventé des règles qui n'existent pas ?
- A-t-il confondu les numéros de ligne ?
- A-t-il oublié un type d'erreur entier (par exemple les règles masquées) ?
- Le texte du rapport est-il d'accord avec son propre JSON ?
Un modèle qui trouve toujours les erreurs « visibles » dans un champ (par exemple une action ou un port) mais jamais celles qui demandent de raisonner sur l'ordre des règles ou sur un réglage absent montre une limite de ce modèle. C'est une conclusion utile.

## 6.4 Mono-agent contre multi-agents
Comparer les deux variantes d'un même framework : le multi-agents est-il plus juste ? plus lent ? plus fragile ? Chaque agent supplémentaire ajoute un appel au modèle, donc du temps et une occasion de se tromper.

## 6.5 Prudence sur les conclusions
Avec 3 répétitions et peu de configurations, vous ne pouvez pas parler de différence « significative » si les chiffres sont proches (par exemple F1 de 0,62 contre 0,66). Dites « comparable » ou « à confirmer ». Une phrase honnête sur les limites vaut mieux qu'une conclusion trop forte.

## 6.6 Noter
Dans `journal.md` : trois constats chiffrés pour chaque framework, et une hypothèse sur la cause de chaque type d'échec.
