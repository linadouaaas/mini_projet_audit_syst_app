# F2 — Exposition non autorisée de l'administration sur le WAN

## 1. Identification

- Identifiant : F2
- Pare-feu : pfSense CE 2.9.2
- Catégorie : Sécurité du plan d'administration
- Gravité estimée : Élevée
- Interface concernée : WAN
- Politique violée : P5
- Configuration de référence : pfsense_01_reference.xml
- Configuration erronée : pfsense_F2_admin_exposed.xml
- Date de l'expérimentation : 22/12/2026

## 2. Description de l'erreur

Ajout d'une règle autorisant l'accès à l'interface
d'administration HTTPS de pfSense depuis le WAN.

Paramètres de la règle :

- Action : Pass
- Interface : WAN
- Famille d'adresses : IPv4
- Protocole : TCP
- Source : 192.168.122.1
- Port source : Any
- Destination : WAN address
- Port de destination : 8443
- Journalisation : activée
- Tracker : 1797966527
- Description : F2- WAN administration exposure

L'accès est volontairement limité à l'hôte simulant
Internet dans l'environnement GNS3.

## 3. Cause technique

La règle explicite autorise les connexions TCP vers
le port d'administration avant l'application du
blocage implicite par défaut.

Cette autorisation viole la politique P5, selon
laquelle l'administration doit être accessible
uniquement depuis le LAN.

## 4. Détection dans le fichier XML

La comparaison des configurations montre :

- Nombre de règles de filtrage en référence : 8.
- Nombre de règles de filtrage avec F2 : 9.
- Nombre de règles ajoutées : 1.
- Nombre de règles supprimées : 0.
- Nombre de règles existantes modifiées : 0.
- Nombre de règles NAT : 2 dans les deux fichiers.
- Configuration NAT : inchangée.
- Identifiant de la nouvelle règle : 1797966527.

La règle ajoutée contient une action pass sur
l'interface wan, avec une destination wanip
et un port TCP 8443.

## 5. Résultats expérimentaux

| Test | Flux | Référence | F2 |
|---|---|---|---|
| T01 | LAN vers administration | OPEN | OPEN |
| T15 | DMZ vers administration | DROPPED | DROPPED |
| T20 | WAN vers administration | DROPPED | OPEN |
| T21 | WAN vers SSH | DROPPED | DROPPED |
| T22 | WAN vers ICMP | DROPPED | DROPPED |

- Contrôles préliminaires réussis : 6/6.
- Tests conformes en référence : 22/22.
- Tests conformes avec F2 : 21/22.
- Nombre d'écarts : 1.
- Taux de conformité de référence : 100 %.
- Taux de conformité avec F2 : 95,45 %.
- Diminution : 4,55 points de pourcentage.

Fichier des résultats :
20261222_2011_F2_admin_exposed.txt

## 6. Analyse des journaux

Une entrée du journal confirme l'autorisation
du trafic par la règle expérimentale :

- Date : 22/12/2026.
- Heure du journal pfSense : 19:12:15.
- Interface : WAN.
- Action : Pass.
- Source : 192.168.122.1:55582.
- Destination : 192.168.122.229:8443.
- Protocole : TCP SYN.
- Tracker : 1797966527.

Le même identifiant apparaît dans le fichier XML,
ce qui permet de corréler la configuration et
le comportement observé.

Un décalage apparent d'une heure entre les horloges
du pare-feu et de l'hôte Ubuntu reste à vérifier.

## 7. Impact sur la sécurité

- Augmentation de la surface d'attaque.
- Exposition non autorisée du plan d'administration.
- Risque de tentatives d'authentification malveillantes.
- Risque d'exploitation de vulnérabilités du WebGUI.
- Violation de la politique de contrôle d'accès.

L'expérience démontre l'accessibilité de l'interface
depuis un hôte WAN spécifique. Elle ne démontre ni
une authentification réussie ni une exposition
sur l'ensemble de l'Internet public.

## 8. Correction recommandée

1. Accéder à Firewall > Rules > WAN.
2. Identifier la règle F2- WAN administration exposure.
3. Supprimer cette règle.
4. Appliquer les modifications.
5. Réinitialiser les états de connexion.
6. Relancer le protocole de tests commun.
7. Vérifier que le test T20 retourne DROPPED.
8. Vérifier que les services HTTP et HTTPS de la DMZ
   restent accessibles depuis le WAN.

## 9. Résultat attendu après correction

- Administration accessible uniquement depuis le LAN.
- Accès WAN vers TCP 8443 bloqué.
- Règles NAT conservées.
- Tests conformes attendus : 22/22.
- Taux de conformité attendu : 100 %.

Validation expérimentale de la correction : réussie.

## 10. Validation expérimentale de la correction

- Date : 22/12/2026 à 20:31.
- Contrôles préliminaires : 6/6.
- Tests conformes : 22/22.
- Écarts résiduels : 0.
- Taux de conformité après correction : 100 %.
- Test T20 : DROPPED.
- Administration depuis le LAN : accessible.
- Services HTTP et HTTPS de la DMZ : accessibles.

La correction est validée expérimentalement.

Fichier des résultats :
20261222_2031_F2_corrected.txt
