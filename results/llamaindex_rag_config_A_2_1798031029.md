## Rapport d'audit - config_A.xml

### Erreur détectée : `administration_exposee`

**Localisation :**
- Menu de l'interface web : **Firewall > Rules > WAN**
- Élément XML : ligne 485 (`firewall/filter/rule: enabled=1, ... interface=wan, ... destination_port=8443`)

**Description :**
La règle autorise l'accès à l'interface d'administration (port 8443) depuis n'importe quelle source (`source_net=any`) sur l'interface WAN. Cela viole la politique de sécurité qui stipule que l'administration doit être accessible uniquement depuis le LAN.

**Risque :**
Un attaquant distant peut accéder à l'interface d'administration du pare-feu, potentiellement pour modifier les règles, installer des backdoors, ou prendre le contrôle du système.

**Gravité :** `high`

**Correction :**
Modifier la règle pour restreindre l'accès au port 8443 uniquement depuis le réseau LAN (192.168.10.0/24). Soit en ajoutant une restriction sur la source, soit en créant une nouvelle règle spécifique pour le LAN et en désactivant la règle actuelle trop permissive.

**Bonne pratique associée :** BP-04 - Réserver l'administration au réseau interne