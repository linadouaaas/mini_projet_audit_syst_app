## Rapport d'audit de pare-feu OPNsense - config_E.xml

### Analyse des règles et configuration

Après examen détaillé de la configuration `config_E.xml`, voici les éléments identifiés :

**Configuration système :**
- Système correctement configuré avec HTTPS activé
- Groupe admins avec scope system (correct)
- **Compte root actif avec mot de passe courant trouvé** → **ERREUR CRITIQUE**

**Interfaces :**
- LAN : vtnet0, 192.168.10.0/24
- WAN : vtnet1, DHCP (lab)
- DMZ : vtnet2 (OPT1), 192.168.20.0/24

**Règles de pare-feu LAN :**
- Règle sequence=1 : **DÉSACTIVÉE** (enabled=0) - permet tout → ignorée car désactivée
- Règle sequence=11 : IPv6, DÉSACTIVÉE → ignorée
- Règle sequence=211 : LAN→DMZ web ports (80/443) ✓ CONFORME
- Règle sequence=311 : LAN→DMZ blocage du reste ✓ CONFORME
- Règle sequence=350 : LAN→Internet DNS (53) ✓ CONFORME
- Règle sequence=411 : LAN→Internet web (80/443) ✓ CONFORME

**NAT :**
- Port forwarding HTTP vers 192.168.20.10 ✓ CONFORME
- Port forwarding HTTPS vers 192.168.20.10 ✓ CONFORME

**Politique DMZ→LAN :**
- Aucune règle active autorisant le trafic DMZ vers LAN → **CONFORME** (blocage par défaut)

**Administration :**
- WebGUI accessible uniquement depuis le LAN (pas de règle d'administration exposée)

---

### ERREUR IDENTIFIÉE

**Type :** `compte_admin_faible`

**Localisation :** 
- Menu : System > User Manager > root user
- Élément XML : ligne 20, `system/user: uid=0, name=root, disabled=0, ... mot_de_passe_courant_trouve=OUI (testé contre 13 mots de passe courants)`

**Risque :** 
Un administrateur système avec un mot de passe faible est une porte d'entrée critique. Un attaquant peut facilement obtenir l'accès complet au système en cas de compromission du réseau.

**Gravité :** `critical`

**Correction :**
1. Désactiver le compte root (`disabled=1`)
2. Créer un compte administrateur dédié avec un mot de passe fort et unique
3. Modifier la configuration SSH pour n'accepter que les connexions depuis des adresses IP de confiance (optionnel mais recommandé)

---

```json
{"erreurs": [{"type": "compte_admin_faible", "element": "system/user/root", "menu": "System > User Manager > root user", "gravite": "critical"}]}
```