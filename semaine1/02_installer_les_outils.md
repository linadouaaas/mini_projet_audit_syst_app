# Étape 2 : installer les outils

**Ce que vous faites :** vous installez 4 logiciels. **Pourquoi :** VS Code pour écrire le code, Python pour l'exécuter, Git pour garder l'historique et partager, Ollama pour faire tourner le modèle.
À faire sur **chaque** ordinateur que vous utiliserez (le vôtre, et vérifier que la station du labo a les mêmes versions).

## 2.1 VS Code
1. Télécharger sur code.visualstudio.com, installer.
2. Ouvrir VS Code, onglet Extensions (carré à gauche, ou Ctrl+Maj+X), installer **Python** (Microsoft) et **GitLens**.
Utilisation : *Fichier > Ouvrir le dossier* ouvre un projet ; *Terminal > Nouveau terminal* ouvre un terminal dans ce dossier. Vous taperez toutes les commandes dans ce terminal.

## 2.2 Python (3.11 ou 3.12)
1. python.org > Downloads. Sous Windows, **cocher « Add Python to PATH »** à l'installation.
2. Vérifier dans un terminal : `python --version` (sous Linux, `python3 --version`).
Attendu : `Python 3.11.x` ou `3.12.x`. Une version trop récente peut empêcher l'installation de certains paquets (CrewAI en particulier) : dans ce cas installer 3.12.
Sous Linux, `python` n'existe parfois pas : utiliser `python3` partout où ce guide écrit `python`.

## 2.3 Git
1. git-scm.com > Download, installer avec les options par défaut.
2. Vérifier : `git --version`.
3. Se présenter à Git (une seule fois par ordinateur) :
```
git config --global user.name "Prénom Nom"
git config --global user.email "votre.adresse@exemple.dz"
```

## 2.4 Ollama
1. Windows/Mac : télécharger l'installateur sur ollama.com. Linux : `curl -fsSL https://ollama.com/install.sh | sh`
2. Vérifier : `ollama --version`. Noter la version dans `journal.md`.
Sous Windows et Mac, Ollama démarre en tâche de fond (icône dans la barre). Sous Linux, le service démarre en général tout seul ; sinon : `ollama serve` dans un terminal dédié, qu'on laisse ouvert.

## Si ça ne marche pas
| Symptôme | Cause probable | Solution |
|---|---|---|
| `python` : commande introuvable | Python pas dans le PATH | Réinstaller en cochant « Add to PATH », ou utiliser `python3` |
| `ollama` : commande introuvable | terminal ouvert avant l'installation | Fermer et rouvrir VS Code |
| `ollama serve` : « address already in use » | Ollama tourne déjà | C'est bon, ne rien faire |

**Terminé quand :** `python --version`, `git --version` et `ollama --version` répondent. Ajouter une ligne dans `journal.md`.
