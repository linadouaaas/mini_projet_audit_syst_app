## Rapport d'audit de configuration config_B.xml

### Erreur détectée :

**Type :** journalisation_absente

**Localisation :** Firewall > Rules > LAN (direction=in)

**Description :** La configuration manque d'une règle explicite de blocage avec journalisation pour tout le trafic non autorisé vers Internet depuis le réseau LAN. Bien que la règle sequence=150 bloque le trafic vers la DMZ, il n'existe pas de règle équivalente pour bloquer et journaliser le reste du trafic vers Internet.

**Risque :** Sans règle explicite de blocage avec journalisation, les tentatives d'accès non autorisées vers Internet depuis le LAN ne sont pas correctement loguées, ce qui empêche la détection d'attaques ou d'activités suspectes.

**Gravité :** medium

**Correction :** Ajouter une règle de blocage avec `log=1` pour tout le trafic non autorisé vers Internet depuis le réseau LAN (Firewall > Rules > LAN). Cette règle doit être placée après les règles d'autorisation spécifiques mais avant la fin des règles.

### Bonnes pratiques associées :
- **BP-06** : Bloquer et journaliser le reste - Terminer la politique par un refus de tout le trafic non prévu, avec journalisation activée, afin de détecter les tentatives suspectes.