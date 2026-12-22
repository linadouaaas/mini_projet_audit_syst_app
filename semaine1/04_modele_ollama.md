# Étape 4 : le modèle local

**Ce que vous faites :** vous téléchargez un modèle et vous créez `audit-model`, la version « figée » que les 3 frameworks utiliseront. **Pourquoi :** il faut que le modèle et ses réglages soient identiques partout.

## 4.1 Télécharger
```
ollama pull qwen3.5:9b
ollama pull nomic-embed-text
```
Le premier est le modèle de langage (quelques Go, patience). Le second sert à la semaine 3 (il transforme du texte en nombres pour la recherche du RAG).
`qwen3.5:9b` est un point de départ raisonnable sur CPU : il sait appeler des outils et reste assez rapide. Le choix final du modèle se décide avec l'encadrant et les autres binômes ; ne passez pas à un plus gros avant la semaine 3.

## 4.2 Vérifier qu'il parle
```
ollama run qwen3.5:9b "Dis bonjour en une phrase"
```
La première réponse est lente (chargement en mémoire). Quitter avec `/bye`.

## 4.3 Créer `audit-model`
Ouvrir le fichier `Modelfile` dans VS Code :
```
FROM qwen3.5:9b
PARAMETER temperature 0
PARAMETER seed 42
PARAMETER num_ctx 8192
```
- `FROM` : le modèle de base.
- `temperature 0` : réponses les plus stables possible (pas d'aléatoire voulu).
- `seed 42` : graine fixe, pour réduire les variations d'un essai à l'autre.
- `num_ctx 8192` : la taille de la « mémoire de travail » en jetons. Trop petite, le modèle oublie le début de la configuration ; trop grande, il ralentit.
**Pourquoi un Modelfile ?** CrewAI parle à Ollama par une interface qui ne transmet pas `num_ctx`. Avec le Modelfile, le réglage est dans le modèle lui-même : les trois frameworks y sont soumis de la même façon.
Créer :
```
ollama create audit-model -f Modelfile
ollama list
```
`audit-model` doit apparaître dans la liste.

## 4.4 Noter
Dans `journal.md` : version d'Ollama, nom exact du modèle, date. Ce sont des informations obligatoires dans le rapport (reproductibilité).

## Si ça ne marche pas
| Symptôme | Solution |
|---|---|
| `connection refused` | Ollama ne tourne pas : `ollama serve` dans un autre terminal |
| Très lent, ordinateur qui rame | Fermer les autres programmes ; le modèle a besoin de plusieurs Go de RAM libre |
| `model ... not found` | Le nom est faux : vérifier avec `ollama list`, ou refaire le `pull` |
| Le modèle n'existe pas sous ce nom dans votre version | Chercher sur ollama.com/library un modèle avec l'étiquette « tools », utiliser son nom dans `FROM`, et l'écrire dans le journal |

**Terminé quand :** `ollama run audit-model "bonjour"` répond.
