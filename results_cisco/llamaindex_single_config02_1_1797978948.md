## Rapport d'audit de la configuration config02.cfg

J'ai analysé la configuration du pare-feu et identifié les erreurs suivantes :

### Erreurs détectées :

1. **Ligne 3 - service_non_securise** : Autorisation du protocole FTP (port 21) depuis n'importe quelle adresse IP vers l'hôte 10.0.0.50. Le FTP est un service non sécurisé qui transmet les données en clair.

2. **Ligne 4 - doublon** : Cette règle est identique à la règle de la ligne 2 (autorisation du trafic HTTPS depuis le réseau 10.1.0.0 vers l'hôte 10.0.0.10). Il s'agit d'une duplication inutile.

3. **Ligne 5 - any_any** : Autorisation du trafic IP "any any" (tous les protocoles et toutes les adresses), ce qui annule toute sécurité précédente. C'est une pratique très dangereuse.

### Résumé des risques :
- Exposition aux attaques via FTP non chiffré
- Règle redondante inutilement complexe
- Ouverture totale du pare-feu à la fin de la liste de règles

```json
{"erreurs": [{"ligne": 3, "type": "service_non_securise"}, {"ligne": 4, "type": "doublon"}, {"ligne": 5, "type": "any_any"}]}
```