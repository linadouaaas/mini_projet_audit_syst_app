# F5 - Utilisation du mot de passe administrateur par défaut

## 1. Identification

- Identifiant : F5
- Pare-feu : pfSense CE 2.9.2
- Catégorie : Authentification non sécurisée
- Compte concerné : admin
- Service concerné : Interface Web d'administration
- Port : TCP 8443 (HTTPS)
- Gravité estimée : Élevée
- Date : 22/12/2026

## 2. Description de la mauvaise configuration

Cette mauvaise configuration consiste à utiliser
le mot de passe administrateur par défaut de pfSense.

Bien que l'accès à l'interface d'administration soit
limité au réseau LAN, un utilisateur disposant d'un
accès à ce réseau pourrait s'authentifier avec les
identifiants par défaut.

La restriction réseau ne remplace donc pas une
politique d'authentification sécurisée.

## 3. Risques de sécurité

- Accès non autorisé à l'interface d'administration.
- Modification des règles de filtrage.
- Modification des paramètres NAT.
- Désactivation de la journalisation.
- Consultation des informations de configuration.
- Compromission potentielle du pare-feu.

Les propriétés de confidentialité, d'intégrité
et de disponibilité peuvent être affectées.

## 4. Analyse de la configuration XML

Fichier de référence :
configs/pfsense_01_reference.xml

Fichier erroné :
configs/pfsense_F5_default_password.xml

Chemin XML du compte administrateur :
system/user

Champ principal concerné :
bcrypt-hash

Résultats de la comparaison :

- Syntaxe XML valide.
- Empreintes SHA-256 vérifiées.
- Nom du compte administrateur inchangé.
- Empreinte du mot de passe modifiée.
- Nombre de règles de filtrage inchangé : 8.
- Ordre des règles inchangé.
- Configuration NAT inchangée.
- Configuration globale de journalisation inchangée.
- Configuration des interfaces inchangée.

Les différences observées dans les règles concernent
les métadonnées de modification (updated) et les
séparateurs graphiques.

Les champs authorizedkeys, expires et ipsecpsk
sont passés de l'état absent à l'état vide.

Les champs dashboardcolumns et webguicss correspondent
aux préférences de l'interface graphique.

Aucune autre modification fonctionnelle n'a été
identifiée dans les éléments examinés.

## 5. Validation expérimentale

Le script commun zone_tests.sh v2 a été exécuté
avec la configuration erronée F5.

Résultats :

- Contrôles préliminaires : 6/6 réussis.
- Nombre total de tests : 22.
- Tests conformes : 22.
- Tests non conformes : 0.

Le test d'authentification complémentaire permet
de mettre en évidence la vulnérabilité liée au
mot de passe par défaut.

Fichier des résultats :
tests/results/20261222_2243_F5_default_password.txt

## 6. Limites des tests de connectivité

Les tests réseau vérifient principalement
l'accessibilité des services et l'application
des règles de filtrage.

Ils ne permettent pas de vérifier directement
la robustesse des identifiants administrateur.

Une configuration peut donc satisfaire les 22 tests
de connectivité tout en présentant une vulnérabilité
d'authentification.

La modification du hash ne suffit pas, à elle seule,
à démontrer l'utilisation du mot de passe par défaut.

Un test d'authentification complémentaire est nécessaire.

## 7. Procédure de correction

1. Accéder à System > User Manager > Users.
2. Modifier le compte administrateur admin.
3. Remplacer le mot de passe par défaut par un
   mot de passe fort, unique et confidentiel.
4. Enregistrer les modifications.
5. Fermer la session d'administration.
6. Vérifier le rejet du mot de passe par défaut.
7. Vérifier l'accès avec le nouveau mot de passe.
8. Réexécuter les tests de connectivité.

## 8. Résultats attendus après correction

- Mot de passe par défaut rejeté.
- Authentification avec le mot de passe sécurisé réussie.
- Interface d'administration accessible depuis le LAN.
- Interface d'administration inaccessible depuis le WAN.
- 22 tests de connectivité conformes.
- Aucune modification de la politique de filtrage.

## 9. Fichiers associés

- configs/pfsense_01_reference.xml
- configs/pfsense_F5_default_password.xml
- configs/pfsense_F5_default_password.sha256
- tests/results/20261222_2243_F5_default_password.txt
- Captures des tests d'authentification.
- Captures de l'analyse XML.

Les fichiers XML bruts peuvent contenir des données
sensibles et doivent être assainis avant leur partage.

## 10. Conclusion

Cette expérimentation démontre que la conformité
des règles de filtrage ne garantit pas à elle seule
la sécurité globale d'un pare-feu.

La sécurité de l'administration nécessite également
une politique d'authentification robuste.

Un système automatisé de détection des mauvaises
configurations doit donc analyser les paramètres
d'authentification en complément des règles réseau.

Statut : mauvaise configuration corrigée et validée.
Validation finale : 22/22 tests conformes et 6/6 contrôles préliminaires réussis.

## 11. Résultats obtenus après correction

- Contrôles préliminaires : 6/6 réussis.
- Tests de connectivité : 22/22 conformes.
- Écarts par rapport à la politique : 0.
- Mot de passe par défaut rejeté.
- Authentification sécurisée réussie.

Fichier des résultats validés :
tests/results/20261222_2305_F5_corrected.txt

Conclusion : correction validée sans dégradation
de la politique de filtrage.
