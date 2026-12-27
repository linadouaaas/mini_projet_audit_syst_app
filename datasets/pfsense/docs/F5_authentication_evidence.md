# F5 — Preuves expérimentales d'authentification

## Environnement

- Pare-feu : pfSense CE 2.9.2
- Compte : admin
- Interface : LAN
- Administration : HTTPS, port 8443
- Date des expérimentations : 22 décembre 2026

## Configuration de référence

- Mot de passe administrateur personnalisé.
- Mot de passe par défaut rejeté.

## Configuration erronée F5

- Réutilisation du mot de passe administrateur par défaut.
- Authentification avec le mot de passe par défaut réussie.
- Modification du champ bcrypt-hash constatée
  dans le fichier XML original.
- Tests de connectivité : 22/22 conformes.
- Contrôles préliminaires : 6/6 réussis.

## Après correction

- Rétablissement d'un mot de passe sécurisé.
- Mot de passe par défaut rejeté.
- Authentification sécurisée réussie.
- Tests de connectivité : 22/22 conformes.
- Contrôles préliminaires : 6/6 réussis.

## Fichiers de résultats

- 20261222_2243_F5_default_password.txt
- 20261222_2305_F5_corrected.txt

## Confidentialité et limites

Les empreintes bcrypt originales ont été remplacées
par la valeur REDACTED dans les fichiers XML partagés.

La vulnérabilité F5 a été vérifiée expérimentalement
par des tests manuels d'authentification.

La seule modification d'une empreinte bcrypt ne suffit
pas à démontrer l'utilisation d'un mot de passe par défaut.

Les fichiers XML anonymisés sont destinés à l'analyse
statique et non à la restauration directe du pare-feu.

## Conclusion

La conformité de la politique de filtrage ne garantit
pas la sécurité de l'authentification administrative.

La détection de F5 nécessite une vérification complémentaire
des mécanismes d'authentification.
