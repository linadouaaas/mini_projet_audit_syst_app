# Étape 4 : contrôler que rien ne manque

**Ce que vous faites :** vous vérifiez le contenu de vos résultats. **Pourquoi :** une ligne manquante ou en double fausse une moyenne sans que personne ne le voie.

## 4.1 Le tableau
```
python grille.py
```
Dans `results/synthese.md`, chaque ligne doit avoir `Essais = nombre de configurations × 3`. Exemple : 5 configurations, donc 15. Il doit y avoir 7 lignes : 3 frameworks × (single, multi) + llamaindex rag.

## 4.2 Que faire si une combinaison est incomplète ou en double
```
python supprimer_mesures.py <framework> <variante>
python bench.py <framework> <variante> 3
```
La première commande supprime les lignes de la combinaison (et garde une copie dans `mesures.csv.bak`), la seconde la refait entièrement.

## 4.3 Autres contrôles
- Dates et heures cohérentes : toutes les séries ont été faites avec la même version d'Ollama et le même modèle (noter `ollama list` dans le journal).
- Aucun fichier `.md` de résultat supprimé.
- Les durées sont plausibles : un essai à 0 seconde signale un problème.
- Le dépôt Git contient tout (`git status` ne montre rien en attente).

## 4.4 Les échecs, pour tous
```
python analyse_echecs.py
```
Copier le tableau dans votre brouillon.

## 4.5 Sauvegarde
```
git add .
git commit -m "S3 : mesures complètes, synthèse"
git push
git tag mesures-v1
git push --tags
```
Le tag `mesures-v1` marque la version exacte des résultats utilisée dans le rapport.
