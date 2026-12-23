## Rapport d'audit de pare-feu OPNsense - config_A.xml

### Analyse des règles et configuration

Après examen détaillé de la configuration, j'ai identifié une erreur par rapport à la politique de sécurité.

---

### Erreur détectée : **administration_exposee**

**Localisation :**
- Menu interface web : `System > User Manager` (compte admin) et `Firewall > Rules > WAN`
- Élément XML : Ligne 485 - `firewall/filter/rule: enabled=1, ... interface=wan, destination_port=8443, description=Remote administration`

**Description :**
Une règle autorise l'accès à l'interface d'administration du pare-feu (port 8443) depuis le réseau WAN (Internet). Selon la politique de sécurité (règle 5), l'administration doit être accessible uniquement depuis le réseau LAN.

**Risque :**
Un attaquant externe pourrait accéder à l'interface d'administration du pare-feu, modifier les règles, désactiver des protections ou prendre le contrôle du système. C'est une faille de sécurité critique.

**Gravité :** **critical**

**Correction :**
Désactiver la règle autorisant l'accès à l'administration depuis le WAN (Firewall > Rules > WAN). L'interface d'administration doit être accessible uniquement depuis le réseau LAN (192.168.10.0/24).

---

### Résumé

| Type d'erreur | Élément | Menu | Gravité |
|---------------|---------|------|---------|
| administration_exposee | firewall/filter/rule (WAN 8443) | Firewall > Rules > WAN | critical |

```json
{"erreurs": [{"type": "administration_exposee", "element": "firewall/filter/rule", "menu": "Firewall > Rules > WAN", "gravite": "critical"}]}
```