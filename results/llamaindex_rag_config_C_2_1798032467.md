## Rapport d'audit de configuration `config_C.xml`

### Erreur détectée :

**Type :** `regle_trop_permissive`  
**Élément :** `firewall/filter/rule` (ligne 316)  
**Menu :** Firewall > Rules > LAN  
**Gravité :** `critical`  

**Description :**  
La règle à la séquence 1 (`sequence=1`) autorise **tout le trafic** depuis le réseau LAN vers n'importe quelle destination (`protocol=any`, `destination_net=any`). Cette règle est activée et s'applique avant les règles plus spécifiques, ce qui annule l'effet des politiques de sécurité définies.

**Risque :**  
Un attaquant pourrait exploiter cette règle pour accéder à des services non autorisés depuis le LAN vers Internet ou d'autres réseaux, compromettant la confidentialité et l'intégrité du réseau.

**Correction :**  
Supprimer ou désactiver la règle "Default allow LAN to any rule". Remplacer par une configuration où seules les règles spécifiques (web, DNS) sont autorisées, suivies d'une règle de blocage par défaut avec journalisation.

**Bonne pratique associée :**  
`BP-01 : Limiter chaque règle au besoin`  
Une règle de pare-feu doit nommer la source, la destination, le protocole et les ports strictement nécessaires. Éviter « any » en source, destination ou port quand un réseau, un hôte ou un service précis suffit.

```json
{"erreurs": [{"type": "regle_trop_permissive", "element": "firewall/filter/rule", "menu": "Firewall > Rules > LAN", "gravite": "critical", "bp": "BP-01"}]}
```