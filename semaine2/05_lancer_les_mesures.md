# Étape 5 : lancer les mesures

**Ce que vous faites :** 4 séries de mesures, une par combinaison (framework × variante). **Pourquoi :** ce sont vos données. Le protocole doit être strictement identique pour tous.

## 5.1 Règles à respecter
1. **Une seule mesure à la fois.** Deux séries en parallèle se partagent le processeur et faussent les durées.
2. **Rien d'autre de lourd** sur la machine pendant les mesures (navigateur chargé, vidéo, autre modèle).
3. **Ne rien modifier** dans `audit_common.py`, les agents ou le `Modelfile` entre deux séries d'un même comparatif. Si vous devez le faire, refaites toutes les séries.
4. Empêcher la mise en veille de l'ordinateur.
5. Garder le terminal ouvert jusqu'à la fin (un message `{'date': ...}` s'affiche à chaque essai).

## 5.2 Les 4 commandes
```
python bench.py langgraph single 3
python bench.py langgraph multi 3
python bench.py crewai single 3
python bench.py crewai multi 3
```
Après **chaque** série :
```
git add results
git commit -m "S2 : mesures langgraph single (3 essais)"
git push
```
Les résultats sont ainsi sauvegardés au fur et à mesure.

## 5.3 Estimer pendant l'attente
Le premier essai donne la durée par essai. Si une série dépasse largement votre estimation, regardez si un essai est bloqué : le délai est de 30 minutes par appel. Vous pouvez interrompre avec Ctrl+C ; les essais déjà écrits restent dans le CSV.

## 5.4 Si une série plante au milieu
1. Corriger la cause (réseau, Ollama arrêté…).
2. Supprimer les lignes de cette combinaison pour éviter les doublons : `python supprimer_mesures.py langgraph multi` (une copie `mesures.csv.bak` est faite).
3. Relancer la série complète de cette combinaison.

## 5.5 Ce que vous récupérez
- `results/mesures.csv` : une ligne par essai.
- `results/<framework>_<variante>_<config>_<essai>_<horodatage>.md` : le rapport brut de l'agent, ou le message d'erreur.
Ne supprimez jamais ces fichiers, même les mauvais : ils servent d'exemples dans le rapport.

**Terminé quand :** les 4 combinaisons ont chacune `nombre de configurations × 3` lignes dans le CSV (vérifier avec `python grille.py` : colonne « Essais »).
