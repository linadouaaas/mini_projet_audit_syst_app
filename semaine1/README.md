# Semaine 1 (17 au 23 décembre) : installer, comprendre, définir l'agent témoin

## En une phrase
Cette semaine, vous préparez le terrain : tout est installé, le modèle tourne, les trois frameworks répondent une première fois, et vous avez compris ce que vous allez mesurer.

## Pourquoi c'est important
Les semaines 2 à 4 supposent que rien ne bloque côté installation. Un problème d'installation découvert en semaine 3 coûte une semaine entière. Cette semaine sert aussi à poser la méthode (même modèle, mêmes réglages, mêmes mesures) : c'est ce qui fait 40 % de la note (« rigueur du protocole et des mesures »).

## Ce que vous aurez à la fin
1. Un dépôt Git partagé avec l'encadrant, contenant le code.
2. Ollama et le modèle `audit-model` qui répondent.
3. Les 3 frameworks testés une fois (une ligne de résultat chacun).
4. Le premier lot de configurations du binôme pare-feux, rangé dans `configs/` et `truth/`.
5. Un état de l'art de 1 à 2 pages.
6. Un journal de bord commencé.

## Temps estimé : 12 à 16 heures à deux
Vous êtes le 19 décembre : il reste 4 jours. Priorité absolue : les étapes 02 à 06 (installation) et l'étape 07 (message au binôme, à envoyer **aujourd'hui**, car ils doivent vous livrer le lot de 5 configurations à la fin de la semaine). L'étape 08 (état de l'art) peut déborder sur le début de la semaine 2.

## Répartition suggérée
| Qui | Étapes |
|---|---|
| Lina Douaa | 02 (outils), 04 (Ollama et modèle), 06 (premier test) |
| Sara | 03 (Git), 05 (Python), 07 (configurations) |
| Les deux ensemble | 01 (comprendre) et 08 (état de l'art : une moitié chacune) |
Chacune doit pouvoir refaire toutes les étapes seule : vous aurez toutes les deux des questions du jury sur l'installation.

## Les étapes (dans l'ordre)
| Fichier | Ce que vous faites | Durée |
|---|---|---|
| `01_comprendre_le_projet.md` | Comprendre la question, les mots, le schéma de l'expérience | 1 h |
| `02_installer_les_outils.md` | VS Code, Python, Git, Ollama | 1 h |
| `03_depot_git.md` | Créer et partager le dépôt | 30 min |
| `04_modele_ollama.md` | Télécharger le modèle, créer `audit-model` | 1 h 30 |
| `05_environnement_python.md` | Environnement virtuel et paquets | 30 min |
| `06_premier_test.md` | Lancer le premier test des 3 frameworks | 2 h |
| `07_jeu_de_configurations.md` | Récupérer et ranger les configurations du binôme | 1 h |
| `08_etat_de_l_art.md` | Rédiger l'état de l'art | 4 à 6 h |
| `checklist.md` | Vérifier avant de passer à la semaine 2 | 10 min |
Modèles à remplir dans `livrables/`.
