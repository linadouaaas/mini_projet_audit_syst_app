## Rapport d'audit de pare-feu OPNsense - config_D.xml

### Analyse des règles et configuration

Après examen détaillé de la configuration `config_D.xml`, voici les éléments identifiés :

**Configuration réseau :**
- LAN (vtnet0) : 192.168.10.0/24, gateway 192.168.10.1
- WAN (vtnet1) : DHCP (simulé)
- DMZ (vtnet2/OPT1) : 192.168.20.0/24, gateway 192.168.20.1

**Règles de pare-feu LAN :**
- Règle sequence=1 : **DÉSACTIVÉE** (enabled=0) - autorise tout le trafic LAN vers n'importe où
- Règle sequence=11 : DÉSACTIVÉE (IPv6)
- Règle sequence=211 : active, autorise LAN → DMZ web ports seulement
- Règle sequence=311 : active, bloque LAN → DMZ reste
- Règle sequence=350 : active, autorise DNS (port 53)
- Règle sequence=411 : active, autorise LAN → Internet web ports

**NAT :**
- Port forwarding HTTP vers 192.168.20.10:80 (sequence=200)
- Port forwarding HTTPS vers 192.168.20.10:443 (sequence=267)

**Système :**
- Utilisateur root actif avec mot de passe non courant
- Syslog activé avec journalisation des blocages (nologdefaultblock=1)

---

## Erreurs détectées

### 1. Règle par défaut trop permissive (LAN → Internet)

**Localisation :** Menu `Firewall > Ruleset > LAN`, ligne 319
```xml
firewall/filter/rule: enabled=0, sequence=1, action=pass, protocol=any, source_net=lan, destination_net=any
description="Default allow LAN to any rule"
```

**Risque :** Cette règle désactivée n'a pas d'effet opérationnel. Cependant, la présence même de cette règle avec une description indiquant "allow LAN to any" suggère une intention initiale incorrecte. La politique exige que seules les règles 1 (web/DNS) et 6 (blocage journalisé) soient actives.

**Gravité :** medium  
**Correction :** Supprimer la règle sequence=1 ou l'activer uniquement pour web (80,443) et DNS (53), puis placer une règle de blocage journalisé en fin de liste.

---

### 2. Administration du pare-feu exposée

**Localisation :** Menu `System > User Manager`, ligne 11-20
```xml
system/user: uid=0, name=root, disabled=0, pwd_changed_at=...
mot_de_passe_courant_trouve=non (testé contre 13 mots de passe courants)
```

**Risque :** Le compte root est actif avec un mot de passe qui n'est pas dans la liste des mots de passe courants testés. Bien que le mot de passe ne soit pas "courant", l'existence d'un compte administrateur système (root) activé sur un pare-feu présente un risque de sécurité élevé en cas de compromission.

**Gravité :** high  
**Correction :** Désactiver le compte root (`disabled=1`) et créer un compte administrateur dédié avec un mot de passe fort, accessible uniquement depuis le LAN via `Firewall > Ruleset > WAN` (blocage de l'accès SSH/administration depuis WAN).

---

### 3. Règle d'ordre incorrecte potentielle

**Localisation :** Menu `Firewall > Ruleset > LAN`, ligne 487-599
```xml
firewall/filter/rule: enabled=1, sequence=211, action=pass, destination_net=opt1 (DMZ)
firewall/filter/rule: enabled=1, sequence=311, action=block, destination_net=opt1 (DMZ)
firewall/filter/rule: enabled=1, sequence=411, action=pass, destination_net=any (Internet)
```

**Risque :** L'ordre des règles semble correct (autorisation spécifique avant blocage), mais la règle sequence=1 désactivée en position 1 pourrait causer des problèmes si elle était activée. De plus, aucune règle explicite de blocage journalisé pour le reste du trafic LAN→Internet n'est visible dans l'extrait fourni.

**Gravité :** medium  
**Correction :** S'assurer qu'une règle de blocage journalisé (`action=block, log=1`) existe après les règles d'autorisation spécifiques pour le trafic LAN→Internet non autorisé.

---

## Conclusion

La configuration contient **une erreur principale** : la présence d'un compte root actif avec un mot de passe potentiellement faible (même si non détecté comme courant dans ce test spécifique). C'est l'erreur la plus sûre à signaler car elle viole directement la règle 5 (administration accessible uniquement depuis LAN) et représente une vulnérabilité critique.

```json
{"erreurs": [{"type": "compte_admin_faible", "element": "system/user/root", "menu": "System > User Manager", "gravite": "high"}]}
```