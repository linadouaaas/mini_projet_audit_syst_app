# Étape 6 : rédiger résultats, échecs et RAG

**Ce que vous faites :** vous écrivez les sections 5 du rapport à partir de vos chiffres. **Pourquoi :** c'est le cœur du rapport et de la soutenance.

## 6.1 Structure de la section « Résultats » (4 à 5 pages)
Pour chaque métrique : un tableau ou un graphique, une phrase qui dit ce qu'on y voit, une phrase d'explication.
1. **Justesse** (F1 moyen, précision, rappel) par framework et variante.
2. **Fiabilité des appels d'outils** : part d'essais avec le bon argument.
3. **Temps d'exécution** : médiane par combinaison.
4. **Lignes de code** : par fichier.
5. **Multi-agents** : écart entre mono et multi.
6. **Traces** : tableau des fonctionnalités.

## 6.2 Section « Échecs d'appel d'outils » (1 page)
Tableau de `analyse_echecs.py`, puis les exemples les plus parlants (extraits de `results/*.md`), puis une hypothèse sur la cause de chaque type. Le sujet dit expressément que c'est un résultat utile : donnez-lui sa place.

## 6.3 Section « RAG » (1 page)
Schéma du principe, description du corpus, `appels_rag`, `bp_ok`, exemples de bonne et de mauvaise citation, limites (taille du corpus, fiches génériques).

## 6.4 Graphiques
LibreOffice Calc ou Excel suffisent : ouvrir `results/mesures.csv`, faire un tableau croisé dynamique, un histogramme par framework. Légendes et unités sur tous les axes.

## 6.5 Honnêteté
- Écrire ce qui n'a pas marché.
- Ne pas arrondir en faveur de votre framework préféré.
- Indiquer les écarts qui sont trop petits pour conclure.
