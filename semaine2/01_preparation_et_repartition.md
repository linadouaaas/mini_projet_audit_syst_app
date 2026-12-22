# Étape 1 : préparation

**Ce que vous faites :** vous vérifiez que tout fonctionne avant de lancer des mesures longues. **Pourquoi :** une mesure de plusieurs heures lancée sur une installation défaillante est une journée perdue.

## 1.1 Remettre le dépôt à jour
```
git pull
```
Activer `.venv` (voir semaine 1, étape 5).

## 1.2 Vérifier Ollama et le modèle
```
ollama list
```
`audit-model` doit être là. Sinon : `ollama create audit-model -f Modelfile`.

## 1.3 Vérifier les données
- Chaque fichier de `configs/` a un fichier de même nom dans `truth/`.
- Les numéros de ligne de `truth/` ont été vérifiés à la main (semaine 1, étape 7).
- Les 5 fichiers `config_A.xml` à `config_E.xml` sont dans `configs/` et leurs 5 réponses dans `truth/` (sans réponse, `bench.py` ignore le fichier). Si les réponses ne sont pas arrivées, **ne pas lancer les vraies mesures** : redemandez-les aux auteurs, et en attendant travaillez les étapes 02 à 04.

## 1.4 Test rapide
```
python bench.py langgraph single 1
```
Si cette commande fonctionne, tout est prêt.

## 1.5 Réserver le créneau
Le règlement du labo prévoit un seul gros modèle à la fois, par créneaux réservés. Estimez la durée avec la formule :
`temps total ≈ nombre de configurations × 3 répétitions × temps par essai × 4 combinaisons`.
Exemple : 5 configurations × 3 × 2 minutes × 4 = 120 minutes. Mesurez le temps d'un essai pendant le test 1.4 et prévoyez 30 % de marge.

## 1.6 Se répartir le travail et le noter
Écrire dans `journal.md` qui fait quoi cette semaine.

**Terminé quand :** le test 1.4 passe, les données sont complètes et le créneau est réservé.
