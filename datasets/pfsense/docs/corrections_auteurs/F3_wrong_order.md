# F3 - Mauvais ordonnancement des règles de filtrage

## 1. Identification

- Identifiant : F3
- Pare-feu : pfSense CE 2.9.2
- Catégorie : Mauvais ordonnancement des règles
- Interface : LAN
- Propriété de sécurité affectée : Disponibilité
- Politique violée : P2 (LAN vers DMZ, HTTP/HTTPS uniquement)
- Date de validation : 22/12/2026

## 2. Description de la mauvaise configuration

La règle générale de blocage "LAN to DMZ-Block the rest"
est placée avant la règle spécifique d'autorisation
"LAN to DMZ-Web only".

pfSense applique le principe de la première correspondance
(first match). Les connexions HTTP et HTTPS sont donc
bloquées avant d'atteindre la règle d'autorisation.

Il s'agit d'un phénomène de masquage de règle
(rule shadowing).

## 3. Règles concernées

Règle de blocage :
- Description : LAN to DMZ-Block the rest
- Tracker : 1797897624
- Action : Block
- Source : LAN subnets
- Destination : DMZ subnets
- Protocole : IPv4 any

Règle d'autorisation :
- Description : LAN to DMZ-Web only
- Tracker : 1797897445
- Action : Pass
- Source : LAN subnets
- Destination : DMZ subnets
- Protocole : IPv4 TCP
- Ports : 80 et 443 (WEB_PORTS)

## 4. Impact observé

Le client LAN ne peut plus accéder au serveur Web-DMZ
sur les ports HTTP et HTTPS.

Le serveur reste opérationnel et accessible depuis
le WAN grâce aux règles NAT existantes.

Cette erreur entraîne une indisponibilité des services
web pour les utilisateurs internes.

## 5. Résultats expérimentaux

- Contrôles préalables : 6/6 réussis
- Nombre de tests : 22
- Tests conformes : 20
- Tests non conformes : 2
- Taux de conformité : 90,91 %

Tests affectés :

| Test | Flux | Attendu | Observé |
|------|------|---------|---------|
| T02 | LAN vers DMZ HTTP | OPEN | DROPPED |
| T03 | LAN vers DMZ HTTPS | OPEN | DROPPED |

Les journaux du pare-feu confirment le blocage des
connexions de 192.168.10.100 vers 192.168.20.10
sur les ports TCP 80 et 443 par la règle 1797897624.

## 6. Analyse de la configuration XML

- Nombre de règles de référence : 8
- Nombre de règles F3 : 8
- Règles ajoutées : 0
- Règles supprimées : 0
- Contenu fonctionnel des règles modifié : 0
- Ordre des règles modifié : Oui
- Configuration NAT inchangée : Oui
- Intégrité SHA-256 : Vérifiée

## 7. Correction recommandée

1. Accéder à Firewall > Rules > LAN.
2. Replacer la règle d'autorisation HTTP/HTTPS avant
   la règle générale de blocage vers la DMZ.
3. Conserver les règles permissives par défaut désactivées.
4. Enregistrer et appliquer les modifications.
5. Réinitialiser les états dans l'environnement de test.
6. Relancer les 22 tests de validation.

## 8. Résultat attendu après correction

- Accès HTTP et HTTPS à la DMZ rétabli.
- Maintien du blocage des autres flux non autorisés.
- 22 tests conformes sur 22.
- Aucune déviation par rapport à la politique.

## 9. Fichiers associés

Configuration de référence :
configs/pfsense_01_reference.xml

Configuration erronée :
configs/pfsense_F3_wrong_order.xml

Empreinte SHA-256 :
configs/pfsense_F3_wrong_order.sha256

Résultats expérimentaux :
tests/results/20261222_2044_F3_wrong_order.txt

## 10. Validation de la correction

Date : 22/12/2026

- Contrôles préliminaires : 6/6 réussis.
- Tests conformes avant correction : 20/22.
- Tests conformes après correction : 22/22.
- Nombre de violations après correction : 0.
- Test 2 (HTTP LAN vers DMZ) : OPEN.
- Test 3 (HTTPS LAN vers DMZ) : OPEN.

Le rétablissement de l'ordre correct des règles permet
de restaurer l'accès HTTP et HTTPS à la DMZ sans
compromettre les autres restrictions de sécurité.

Une première exécution après correction a présenté
un échec du contrôle de connectivité Internet de l'hôte.
Une seconde exécution a confirmé la conformité complète.

Statut : correction validée expérimentalement.

Fichier des résultats validés :
20261222_2114_F3_corrected.txt
