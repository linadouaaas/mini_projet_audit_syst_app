"""Jeu de données FortiGate 800C (FortiOS 5.6.14), partie 1 : 5 configurations, une erreur chacune."""
from ._modele import fabriquer

NOM = "fortigate"
POLITIQUE = """NETWORK
  Zone   Interface   Network            Firewall address   Devices
  LAN    port7       192.168.10.0/24    192.168.10.1       client PCs
  WAN    port13      DHCP               192.0.2.10         Internet side
  DMZ    port8       192.168.20.0/24    192.168.20.1       web server 192.168.20.10
  VPN    fwlab_vpn   10.99.0.0/24       -                  remote site, through an IPsec
                                                           tunnel with 192.0.2.20
SECURITY POLICY
  1) LAN -> Internet: allow web (TCP 80, 443) and DNS (53) only
  2) LAN -> DMZ: allow web (TCP 80, 443) only
  3) Internet -> DMZ web server: allow TCP 80 and 443 through port forwarding (VIP)
  4) DMZ -> LAN: block
  5) Firewall administration: reachable from the LAN only, with a password
  6) Everything else: block and log
     - Every explicit firewall policy must have traffic logging enabled.
     - This applies to ACCEPT and DENY policies, including VPN policies.
     - "set logtraffic disable" on an explicit policy is a violation.
     - An explicit policy should use "set logtraffic all" or an equivalent setting that enables traffic logging.
  7) VPN: one IPsec tunnel between the LAN and the remote site only
     - remote site -> LAN: web (TCP 80, 443) and ping only
     - remote site -> the firewall itself: block
     - LAN -> remote site: web (TCP 80, 443) only
HOW TO READ THE FILES
- Policies are checked in the order of the file, not by ID number. The first policy
  that matches decides.
- A policy without "set action" is a DENY policy (the default value is not written).
- Traffic that matches no policy is blocked (implicit deny).
NOT MISTAKES
- Pairs of interfaces without any policy (for example VPN -> DMZ): the implicit deny
  blocks them. It is not logged on this firewall: known limit, the same in all files.
- "set defaultgw disable" on port13 and the DHCP address: choices of the lab.
- "set peertype any", the tunnel algorithms (aes256-sha256, DH group 14) and ping
  allowed on port7 and port8.
- <placeholder>: the value existed and was removed before sharing. Addresses in
  192.0.2.x are example addresses.
- The files are extracts: other sections of the FortiGate are not included.
- Do not load these files into a firewall: they are for analysis only.
- Two VIPs may use the same external IP when they forward different external
  ports (for example TCP 80 and TCP 443) to the same web server.
  This is valid port forwarding and is not a NAT error by itself.
- Do not require a different external IP for each forwarded service.
"""
globals().update(fabriquer("FortiGate", "fortigate-v1", POLITIQUE, "firewall vip", "Policy & Objects > Virtual IPs", au_plus_une=False))
