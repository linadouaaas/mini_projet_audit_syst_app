# F4 - Désactivation de la journalisation des règles

## 1. Identification

- Identifiant : F4
- Pare-feu : pfSense CE 2.9.2
- Catégorie : Journalisation insuffisante
- Interfaces : LAN et WAN
- Propriétés affectées : Traçabilité, auditabilité et surveillance
- Date de validation : 22/12/2026

## 2. Description de la mauvaise configuration

La journalisation est désactivée sur les six règles
de filtrage personnalisées actives.

Les actions de filtrage, les protocoles, les sources,
les destinations et l'ordre des règles restent inchangés.

La configuration globale de journalisation reste active.
La mauvaise configuration concerne uniquement la
journalisation individuelle des six règles.

## 3. Règles concernées

| Interface | Description | Tracker |
|---|---|---|
| WAN | NAT internet to DMZ Web - HTTP | 1797955465 |
| WAN | NAT internet to DMZ web-HTTPS | 1797956002 |
| LAN | LAN to DMZ-Web only | 1797897445 |
| LAN | LAN to DMZ-Block the rest | 1797897624 |
| LAN | LAN-DNS access | 1797897729 |
| LAN | LAN-Internet Web access | 1797897842 |

## 4. Détection dans la configuration XML

L'analyse du fichier XML révèle l'absence de
l'élément de journalisation <log/> dans les six
règles concernées, contrairement à la référence.

Résultats de la comparaison :

- Syntaxe XML valide.
- Nombre de règles : 8 dans les deux configurations.
- Règles ajoutées : 0.
- Règles supprimées : 0.
- Règles dont la journalisation est modifiée : 6.
- Autres modifications des règles : 0.
- Ordre des règles inchangé.
- Configuration NAT inchangée.
- Configuration globale de journalisation inchangée.

Les empreintes SHA-256 des deux fichiers sont vérifiées.

## 5. Risques et conséquences

- Perte de visibilité sur les connexions autorisées.
- Absence de traces pour certains flux bloqués.
- Difficulté de détection des activités suspectes.
- Difficulté d'investigation après un incident.
- Réduction de la capacité d'audit du pare-feu.

Le filtrage reste fonctionnel, mais la surveillance
des flux concernés devient insuffisante.

## 6. Validation expérimentale

Le script commun zone_tests.sh a été exécuté
sur la configuration erronée.

Résultats validés à 21:51 :

- Contrôles préliminaires réussis : 6/6.
- Tests de connectivité conformes : 22/22.
- Écarts de connectivité : 0.
- Taux de conformité des tests : 100 %.

Un test ciblé a également confirmé :

- HTTP du LAN vers la DMZ : HTTP 200 OK.
- ICMP du LAN vers la DMZ : 100 % de perte.

L'absence de nouvelles traces correspondantes
dans les journaux démontre le défaut de journalisation.

Les journaux des règles implicites de blocage
restent disponibles.

Cette mauvaise configuration ne peut pas être
détectée par les seuls tests de connectivité.

## 7. Procédure de correction

Dans l'interface Web de pfSense :

1. Accéder à Firewall > Rules > LAN.
2. Modifier chacune des quatre règles actives
   personnalisées de l'interface LAN.
3. Cocher l'option :
   Log packets that are handled by this rule.
4. Enregistrer chaque règle.
5. Accéder à Firewall > Rules > WAN.
6. Réactiver la journalisation sur les deux règles
   associées aux redirections NAT HTTP et HTTPS.
7. Enregistrer et appliquer les modifications.
8. Générer de nouveaux flux HTTP et ICMP.
9. Vérifier leur présence dans les journaux.

Ne pas modifier les actions de filtrage,
l'ordre des règles ou la configuration NAT.

## 8. Résultat attendu après correction

- Journalisation réactivée sur les six règles.
- Trafic HTTP autorisé et journalisé.
- Trafic ICMP bloqué et journalisé.
- Politique de filtrage inchangée.
- 22 tests de connectivité conformes.
- Aucun écart par rapport à la politique de référence.

## 9. Fichiers associés

Configuration de référence :
configs/pfsense_01_reference.xml

Configuration erronée :
configs/pfsense_F4_logging_disabled.xml

Empreinte SHA-256 :
configs/pfsense_F4_logging_disabled.sha256

Résultats expérimentaux validés :
tests/results/20261222_2151_F4_logging_disabled.txt

Exécution préliminaire avec contrôle Internet échoué :
tests/results/20261222_2129_F4_logging_disabled.txt

## 10. Validation de la correction

Statut : correction validée expérimentalement.

La validation nécessite la confirmation du
rétablissement de la journalisation ainsi que
la réussite des 22 tests de connectivité.

### Résultats obtenus après correction

Date : 22/12/2026 à 22:03 CET.

- Contrôles préliminaires réussis : 6/6.
- Tests conformes : 22/22.
- Écarts : 0.
- Journalisation réactivée sur les six règles.
- HTTP LAN vers DMZ : 200 OK.
- ICMP LAN vers DMZ : 100 % de perte.
- Présence des traces HTTP et ICMP confirmée.
- Présence des traces DNS et HTTPS confirmée.

La correction rétablit la traçabilité des flux
sans modifier le comportement du filtrage.

Cette expérience démontre que les tests de
connectivité seuls ne suffisent pas à détecter
les défauts de journalisation.

Fichier des résultats validés :
tests/results/20261222_2203_F4_corrected.txt
