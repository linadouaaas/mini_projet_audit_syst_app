## Rapport d'audit de pare-feu OPNsense - config_B.xml

### Analyse des règles et configuration

Après examen détaillé de la configuration `config_B.xml`, voici les éléments identifiés :

**Configuration réseau :**
- LAN : vtnet0, 192.168.10.0/24, gateway 192.168.10.1
- WAN : vtnet1, DHCP (lab Internet)
- DMZ : vtnet2 (OPT1), 192.168.20.0/24, gateway 192.168.20.1

**Règles de pare-feu LAN :**
1. Règle sequence=1 : **DÉSACTIVÉE** (enabled=0) - autorise tout le trafic LAN vers n'importe où
2. Règle sequence=11 : DÉSACTIVÉE (IPv6)
3. Règle sequence=150 : BLOQUE LAN → DMZ pour le reste
4. Règle sequence=211 : AUTORISE LAN → DMZ web ports (80, 443)
5. Règle sequence=350 : AUTORISE LAN → Internet DNS (port 53)
6. Règle sequence=411 : AUTORISE LAN → Internet web (80, 443)

**NAT :**
- Port forwarding HTTP vers 192.168.20.10:80 (sequence=200)
- Port forwarding HTTPS vers 192.168.20.10:443 (sequence=300)

**Administration :**
- SSH group=admins
- Pas de règle d'administration web visible dans les règles firewall

### Erreurs identifiées

**Erreur 1 : ordre_regles_incorrect**

**Localisation :** Menu `Firewall > Rules > LAN`
- Élément XML : ligne 316 (firewall/filter/rule sequence=1) et ligne 484 (sequence=211)
- **Problème :** La règle de blocage par défaut (sequence=1, enabled=0) est placée AVANT les règles d'autorisation spécifiques. Bien que cette règle soit actuellement désactivée, si elle était activée, elle autoriserait tout le trafic LAN vers Internet et DMZ, violant la politique de sécurité.
- **Risque :** Si la règle sequence=1 est activée (enabled=1), tous les paquets du LAN seraient autorisés sans restriction, contournant toutes les règles de filtrage spécifiques.
- **Gravité :** medium
- **Correction :** Supprimer ou désactiver complètement la règle sequence=1. Les règles d'autorisation spécifiques doivent être placées avant toute règle de blocage par défaut. La structure correcte serait : règles d'autorisation spécifiques (web, DNS) → règle de blocage du reste.

**Note importante :** Toutes les autres règles semblent conformes à la politique :
- Règle LAN→DMZ bloque le reste (sequence=150) ✓
- NAT HTTP/HTTPS vers le serveur web DMZ est correct ✓
- Pas de règle autorisant DMZ→LAN visible ✓
- Administration web n'est pas explicitement exposée hors du LAN ✓

```json
{"erreurs": [{"type": "ordre_regles_incorrect", "element": "firewall/filter/rule sequence=1", "menu": "Firewall > Rules > LAN", "gravite": "medium"}]}
```