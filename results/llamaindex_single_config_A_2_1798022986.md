## Rapport d'audit de pare-feu OPNsense - config_A.xml

### Analyse des règles et configuration

Après examen détaillé de la configuration, voici les éléments identifiés :

**Configuration système :**
- Système correctement configuré avec optimisation normale
- Interface WAN (vtnet1) en DHCP
- Interface LAN (vtnet0) : 192.168.10.0/24
- Interface DMZ/OPT1 (vtnet2) : 192.168.20.0/24

**Règles de pare-feu :**
- Règle par défaut LAN→Internet désactivée (enabled=0) - conforme
- Règle DNS LAN→Internet activée (seq 429) - conforme à la politique 1
- Règle LAN→DMZ web activée (seq 541) - conforme à la politique 2
- Règle LAN→DMZ blocage du reste activée (seq 597) - conforme à la politique 2
- Règle WAN→DMZ HTTP/HTTPS activées (nat redirections seq 200, 300) - conformes à la politique 3
- **Règle administration distante activée** (seq 485) : permet l'accès au port 8443 depuis n'importe quelle source WAN

### Erreur identifiée

**Type :** `administration_exposee`

**Localisation :** 
- Menu : Firewall > Rules > WAN
- Élément XML : ligne 485, firewall/filter/rule avec interface=wan, destination_port=8443

**Description :** Une règle autorise l'accès à l'interface web d'administration (port 8443) depuis le réseau WAN. Selon la politique de sécurité point 5, l'administration du pare-feu doit être accessible uniquement depuis le LAN.

**Risque :** Exposition des interfaces d'administration à des attaques externes, possibilité de prise de contrôle du pare-feu par un attaquant distant.

**Gravité :** high

**Correction :** Désactiver la règle WAN→8443 ou modifier la règle pour qu'elle n'autorise l'accès que depuis le réseau LAN (source_net=lan au lieu de any).

---

```json
{"erreurs": [{"type": "administration_exposee", "element": "firewall/filter/rule", "menu": "Firewall > Rules > WAN", "gravite": "high"}]}
```