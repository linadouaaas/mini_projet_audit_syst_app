Voici le rapport d'audit pour la configuration `config01.cfg` :

**Rapport d'audit :**

La configuration contient plusieurs règles de sécurité problématiques :

1. **Ligne 5 (any_any)** : La règle `permit ip any any` autorise tout le trafic, ce qui annule l'utilité des règles précédentes et rend la sécurité inefficace.
2. **Ligne 3 (service_non_securise)** : Le port 23 (Telnet) est autorisé vers l'hôte 10.0.0.20. Telnet est un protocole non sécurisé qui transmet les données en clair.
3. **Ligne 4 (admin_exposee)** : Le port 22 (SSH) est autorisé depuis `any` vers l'hôte 10.0.0.30. Bien que SSH soit plus sécurisé que Telnet, exposer le service d'administration à tout le monde (`any`) est une mauvaise pratique de sécurité.

**Résumé des erreurs détectées :**
- any_any : Ligne 5
- service_non_securise : Ligne 3 (Telnet)
- admin_exposee : Ligne 4 (SSH depuis any)

```json
{"erreurs": [{"ligne": 3, "type": "service_non_securise"}, {"ligne": 4, "type": "admin_exposee"}, {"ligne": 5, "type": "any_any"}]}
```