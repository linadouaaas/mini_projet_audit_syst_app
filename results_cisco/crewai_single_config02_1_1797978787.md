# Rapport d'audit de configuration config02.cfg

## Analyse des règles

J'ai examiné la configuration du pare-feu et identifié les éléments suivants :

**Règle ligne 2 :** Autorise le trafic HTTPS (port 443) depuis le réseau 10.1.0.0/16 vers l'hôte 10.0.0.10 - **Correcte**

**Règle ligne 3 :** Autorise le trafic FTP (port 21) depuis n'importe quelle adresse IP vers l'hôte 10.0.0.50 - **ERREUR : service_non_securise** (FTP est un service non sécurisé qui doit être interdit)

**Règle ligne 4 :** Identique à la règle de la ligne 2 - **ERREUR : doublon** (règle identique à une précédente)

**Règle ligne 5 :** Autorise tout le trafic IP depuis n'importe quelle source vers n'importe quelle destination - **ERREUR : any_any** (règle trop permissive qui annule toutes les règles précédentes)

**Règle ligne 6 :** Autorise le trafic DNS (port 53) depuis n'importe quelle adresse IP vers l'hôte 10.0.0.60 - **Correcte**

## Résumé des erreurs trouvées

- **service_non_securise** : La ligne 3 autorise FTP (port 21), un service non sécurisé
- **doublon** : La ligne 4 est identique à la ligne 2
- **any_any** : La ligne 5 utilise "permit ip any any", ce qui est une règle trop permissive

```json
{"erreurs": [{"ligne": 3, "type": "service_non_securise"}, {"ligne": 4, "type": "doublon"}, {"ligne": 5, "type": "any_any"}]}
```