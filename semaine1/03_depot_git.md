# Étape 3 : le dépôt Git

**Ce que vous faites :** vous mettez le code dans un dépôt partagé. **Pourquoi :** c'est un livrable (« les 3 implémentations dans Git, résultats bruts gardés dans le dépôt »), et l'historique de vos commits prouve votre travail progressif.

## Idées de base
- **Dépôt (repository)** : le dossier du projet avec tout son historique.
- **Commit** : une photo du projet à un instant, avec un message.
- **Push / pull** : envoyer vos commits vers le serveur / récupérer ceux de l'autre.

## 3.1 Préparer le dossier
1. Dézipper `audit-agents.zip` à un endroit simple (pas dans un dossier synchronisé comme OneDrive, qui peut gêner Git).
2. VS Code > *Fichier > Ouvrir le dossier* > `audit-agents`.

## 3.2 Premier commit
Dans le terminal de VS Code :
```
git init
git add .
git commit -m "Départ : kit de mesure"
```
`git init` crée l'historique ; `git add .` choisit tous les fichiers ; `git commit` enregistre.

## 3.3 Dépôt en ligne
1. Sur GitHub ou GitLab, créer un dépôt **privé** vide, nommé par exemple `mini-projet-agents`.
2. Inviter : l'encadrant (Dr Harkat) et votre binôme.
3. Dans le terminal (remplacer l'adresse par celle de votre dépôt) :
```
git branch -M main
git remote add origin https://github.com/VOTRE_COMPTE/mini-projet-agents.git
git push -u origin main
```
GitHub demande une connexion : utiliser un « token d'accès personnel » à la place du mot de passe (Settings > Developer settings > Personal access tokens), ou l'application GitHub Desktop.

## 3.4 Travailler à deux sans se gêner
- Avant de commencer : `git pull`.
- Après avoir fini un morceau : `git add .`, `git commit -m "message clair"`, `git push`.
- Ne pas modifier le même fichier en même temps. Répartition simple : une personne par fichier ou par framework.
- Le dossier `.venv` ne doit jamais être commité (déjà exclu par `.gitignore`).
- **Le dossier `results/` doit être commité** : ce sont vos résultats bruts.

## Bons messages de commit
`S2 : mesures langgraph single (3 essais)` est bon. `modif` ne l'est pas.

**Terminé quand :** vous voyez le code sur le site GitHub/GitLab depuis le compte de votre binôme, et l'encadrant a reçu l'invitation.
