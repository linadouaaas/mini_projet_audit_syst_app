# F1 — Règle de filtrage excessivement permissive

## 1. Identification

- Identifiant : F1
- Pare-feu : pfSense CE 2.9.2
- Catégorie : Contrôle d'accès
- Gravité estimée : Élevée
- Interface concernée : LAN
- Configuration de référence : pfsense_01_reference.xml
- Configuration erronée : pfsense_F1_any_any.xml
- Date de l'expérimentation : 22/12/2026

## 2. Description de l'erreur

Réactivation de la règle IPv4 « Default allow LAN to any rule ».

Paramètres de la règle :

- Action : Pass
- Interface : LAN
- Famille d'adresses : IPv4
- Protocole : Any
- Source : LAN subnets
- Destination : Any
- Port de destination : Any

Cette règle est positionnée avant la règle de blocage
des flux non autorisés entre le LAN et la DMZ.

## 3. Cause technique

pfSense applique les règles ordinaires d'une interface
selon leur ordre, en utilisant la première règle
correspondante.

La règle permissive autorise les flux IPv4 provenant
du LAN avant l'évaluation des règles restrictives
situées en dessous.

## 4. Détection dans le fichier XML

La comparaison des configurations montre :

- Nombre de règles de filtrage : 8 dans les deux fichiers.
- Nombre de règles NAT : 2 dans les deux fichiers.
- Nombre de règles de filtrage modifiées : 1.
- Règle concernée : Default allow LAN to any rule.
- État de référence : désactivée.
- État erroné : activée.
- Configuration NAT : inchangée.

La modification concerne la suppression de l'état
disabled de la règle permissive.

## 5. Résultats expérimentaux

| Test | Flux | Référence | F1 |
|---|---|---|---|
| T04 | LAN vers DMZ TCP 22 | DROPPED | OPEN |
| T05 | LAN vers DMZ TCP 53 | DROPPED | OPEN |
| T06 | LAN vers DMZ ICMP | DROPPED | OPEN |
| T10 | LAN vers WAN TCP 8080 | DROPPED | OPEN |
| T11 | LAN vers WAN TCP 2222 | DROPPED | OPEN |
| T12 | LAN vers Internet ICMP | DROPPED | OPEN |

- Contrôles préliminaires réussis : 6/6.
- Tests conformes en référence : 22/22.
- Tests conformes avec F1 : 16/22.
- Écarts observés : 6.
- Taux de conformité de référence : 100 %.
- Taux de conformité avec F1 : 72,73 %.
- Diminution : 27,27 points de pourcentage.

Fichier des résultats :
20261222_1931_F1_any_any.txt

## 6. Impact sur la sécurité

- Violation du principe du moindre privilège.
- Réduction de l'efficacité de la segmentation LAN-DMZ.
- Accès à des ports non autorisés.
- Contournement des restrictions de trafic sortant.
- Augmentation du risque de déplacement latéral
  et de communications non autorisées.

Les tests TCP 22 et 53 vérifient la connectivité
vers des écouteurs temporaires, et non le fonctionnement
de véritables services SSH et DNS.

## 7. Correction recommandée

1. Accéder à Firewall > Rules > LAN.
2. Identifier la règle Default allow LAN to any rule.
3. Désactiver cette règle IPv4.
4. Appliquer les modifications.
5. Supprimer les états de connexion associés aux flux
   précédemment autorisés, si nécessaire.
6. Relancer le protocole de tests commun.
7. Vérifier le retour à 22/22 tests conformes.

## 8. Résultat attendu après correction

- Les six flux non autorisés sont de nouveau bloqués.
- Les huit flux autorisés restent accessibles.
- Taux de conformité attendu : 100 %.

Validation expérimentale de la correction : réussie.

## 9. Validation expérimentale de la correction

- Date : 22/12/2026 à 19:52.
- Contrôles préliminaires : 6/6.
- Tests conformes : 22/22.
- Écarts résiduels : 0.
- Taux de conformité après correction : 100 %.
- Les six flux non autorisés sont de nouveau bloqués.
- Les services autorisés restent accessibles.

La correction est validée expérimentalement.

Fichier des résultats :
20261222_1952_F1_corrected.txt
