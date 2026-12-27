# Mini-projet - Analyse des mauvaises configurations de pfSense

## Informations generales

- Realisation : Ramdani Ilhem
- Pare-feu : pfSense CE 2.9.2
- Environnement : GNS3, QEMU/KVM et Docker
- Systeme hote : Ubuntu 24.04 LTS
- Livraison : Semaine 1
- Date des experimentations : 22/12/2026

## Objectif

Fournir un jeu de configurations de pare-feu
destine au developpement et a l'evaluation
d'agents IA de detection et de correction
des mauvaises configurations.

## Topologie

- WAN : 192.168.122.0/24
- Adresse WAN du pare-feu : 192.168.122.229
- LAN : 192.168.10.0/24
- Passerelle LAN : 192.168.10.1
- Client LAN : 192.168.10.100
- DMZ : 192.168.20.0/24
- Passerelle DMZ : 192.168.20.1
- Serveur Web DMZ : 192.168.20.10
- Administration HTTPS : TCP 8443

## Politique de securite

P1 : LAN vers Internet, Web et DNS autorises.
P2 : LAN vers DMZ, HTTP et HTTPS uniquement.
P3 : WAN vers DMZ, HTTP et HTTPS via NAT.
P4 : DMZ vers LAN interdit.
P5 : Administration accessible uniquement depuis le LAN.
P6 : Tout autre trafic non autorise est bloque.

## Configurations fournies

| ID | Mauvaise configuration | Ecarts sur 22 tests |
|---|---|---:|
| REF | Configuration de reference | 0 |
| F1 | Regle LAN trop permissive | 6 |
| F2 | Administration exposee sur WAN | 1 |
| F3 | Mauvais ordonnancement des regles | 2 |
| F4 | Journalisation desactivee | 0 |
| F5 | Mot de passe administrateur par defaut | 0 |

## Organisation des fichiers

- configs/ : six configurations XML assainies
  et leurs empreintes SHA-256.
- corrections/ : cinq fiches de correction.
- tests/zone_tests.sh : script commun de validation
  utilise pour pfSense et OPNsense.
- tests/results/ : onze executions experimentales
  avec controles preliminaires valides.
- docs/ : synthese des resultats et preuves
  complementaires d'authentification.

## Methodologie

Chaque mauvaise configuration a ete introduite
individuellement dans le pare-feu.

La configuration erronnee a ete exportee et analysee,
puis la correction a ete appliquee et testee.

Les 22 tests de connectivite sont conformes
apres chaque correction.

Deux executions preliminaires dont le controle
Internet a echoue sont conservees localement,
mais exclues du jeu de resultats valide.

## Confidentialite

Les fichiers XML partages sont des copies assainies.

Les empreintes de mots de passe, les cles privees
et les communautes SNMP identifiees ont ete masquees.

Les configurations originales sont conservees
localement et ne sont pas incluses dans cette livraison.

Les fichiers XML assainis sont destines a
l'analyse statique et non a la restauration directe.

## Limites

Les tests de connectivite ne permettent pas
de detecter directement F4 et F5.

F4 necessite une analyse des parametres de
journalisation et des journaux du pare-feu.

F5 necessite une verification complementaire
de l'authentification. Les empreintes originales
etant masquees, la detection du mot de passe
par defaut ne peut pas reposer uniquement
sur le fichier XML partage.

Les fiches de correction constituent les
reponses attendues pour l'evaluation des agents IA.
Elles doivent etre exclues des entrees lors
d'une evaluation a l'aveugle.
