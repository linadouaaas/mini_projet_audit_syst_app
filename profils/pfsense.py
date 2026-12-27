"""Jeu de données pfSense CE 2.9.2 (binôme : Ramdani) : 5 configurations erronées + 1 référence sans erreur."""
from ._modele import fabriquer

NOM = "pfsense"
POLITIQUE = """NETWORK
  WAN  192.168.122.0/24, firewall address 192.168.122.229 (simulated Internet)
  LAN  192.168.10.0/24, firewall 192.168.10.1, client 192.168.10.100
  DMZ  192.168.20.0/24, firewall 192.168.20.1, web server 192.168.20.10
  Firewall administration: HTTPS, TCP 8443
SECURITY POLICY
  P1) LAN -> Internet: web and DNS allowed
  P2) LAN -> DMZ: HTTP and HTTPS only
  P3) WAN -> DMZ: HTTP and HTTPS through NAT
  P4) DMZ -> LAN: forbidden
  P5) Administration reachable from the LAN only
  P6) Any other traffic not allowed is blocked
HOW TO READ THE FILE
  - Rules are applied in the order of the file, per interface: the first matching rule wins (no sequence number).
  - log=oui means the rule logs; désactivée=oui means the rule is disabled and has no effect.
  - An empty password hash replaced by REDACTED cannot be tested."""
globals().update(fabriquer("pfSense", "pfsense-v1", POLITIQUE, "filter/rule", "Firewall > Rules > LAN", au_plus_une=True))
