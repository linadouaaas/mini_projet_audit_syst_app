Voici les éléments numérotés de la configuration :

*   **Ligne 5:** system: optimization=normal, hostname=OPNsense, domain=lab.local, dnsallowoverride=1, timezone=Africa/Algiers, webgui(protocol=https, ssl-certref=6b282e246697f), disablenatreflection=yes, usevirtualterminal=1, bogons(interval=monthly), pf_share_forward=1, lb_use_sticky=1, ssh(group=admins), dnsserver=1.1.1.1, dnsserver=8.8.8.8
*   **Ligne 11:** system/group: gid=1999, name=admins, scope=system, description=System Administrators, priv=page-all, member=0
*   **Ligne 20:** system/user: uid=0, name=root, disabled=0, scope=system, pwd_changed_at=1797796427.7672, descr=System Administrator, mot_de_passe_courant_trouve=non (testé contre 13 mots de passe courants)
*   **Ligne 86:** interfaces/wan: if=vtnet1, enable=1, blockbogons=1, ipaddr=dhcp, alias-subnet=32, adv_dhcp_pt_values=SavedCfg, ipaddrv6=dhcp6, dhcp6-ia-pd-len=0
*   **Ligne 141:** interfaces/lan: enable=1, if=vtnet0, ipaddr=192.168.10.1, subnet=24
*   **Ligne 153:** interfaces/lo0: internal_dynamic=1, descr=Loopback, enable=1, if=lo0, ipaddr=127.0.0.1, ipaddrv6=::1, subnet=8, subnetv6=128, type=none, virtual=1
*   **Ligne 165:** interfaces/opt1: if=vtnet2, enable=1, ipaddr=192.168.20.1, subnet=24
*   **Ligne 220:** syslog: nologdefaultblock=1
*   **Ligne 224:** nat/outbound: mode=automatic
*   **Ligne 227:** nat/rule(redirection): sequence=200, disabled=0, nordr=0, interface=wan, ipprotocol=inet, protocol=tcp, source(network=any, not=0), destination(network=wanip, port=http, not=0), target=192.168.20.10, local-port=http, log=0, descr=Internet to DMZ web - HTTP, nosync=0, pass=rule
*   **Ligne 267:** nat/rule(redirection): sequence=300, disabled=0, nordr=0, interface=wan, ipprotocol=inet, protocol=tcp, source(network=any, not=0), destination(network=wanip, port=https, not=0), target=192.168.20.10, local-port=https, log=0, descr=Internet to DMZ web - HTTPS, nosync=0, pass=rule
*   **Ligne 317:** firewall/filter/general: (vide)
*   **Ligne 319:** firewall/filter/rule: enabled=0, statetype=keep, sequence=1, action=pass, quick=1, interfacenot=0, interface=lan, direction=in, ipprotocol=inet, protocol=any, source_net=lan, source_not=0, destination_net=any, destination_not=0, disablereplyto=0, log=0, allowopts=0, nosync=0, nopfsync=0, tcpflags_any=0, description=Default allow LAN to any rule
*   **Ligne 375:** firewall/filter/rule: enabled=0, statetype=keep, sequence=11, action=pass, quick=1, interfacenot=0, interface=lan, direction=in, ipprotocol=inet6, protocol=any, source_net=lan, source_not=0, destination_net=any, destination_not=0, disablereplyto=0, log=0, allowopts=0, nosync=0, nopfsync=0, tcpflags_any=0, description=Default allow LAN IPv6 to any rule
*   **Ligne 487:** firewall/filter/rule: enabled=1, statetype=keep, sequence=211, action=pass, quick=1, interfacenot=0, interface=lan, direction=in, ipprotocol=inet, protocol=TCP, source_net=lan, source_not=0, destination_net=opt1, destination_not=0, destination_port=web_ports, disablereplyto=0, log=0, allowopts=0, nosync=0, nopfsync=0, tcpflags_any=0, description=LAN to DMZ - web only
*   **Ligne 543:** firewall/filter/rule: enabled=1, statetype=keep, sequence=311, action=block, quick=1, interfacenot=0, interface=lan, direction=in, ipprotocol=inet, protocol=any, source_net=lan, source_not=0, destination_net=opt1, destination_not=0, disablereplyto=0, log=0, allowopts=0, nosync=0, nopfsync=0, tcpflags_any=0, description=LAN to DMZ - block the rest
*   **Ligne 431:** firewall/filter/rule: enabled=1, statetype=keep, sequence=350, action=pass, quick=1, interfacenot=0, interface=lan, direction=in, ipprotocol=inet, protocol=TCP/UDP, source_net=lan, source_not=0, destination_net=any, destination_not=0, destination_port=domain, disablereplyto=0, log=0, allowopts=0, nosync=0, nopfsync=0, tcpflags_any=0, description=LAN - DNS
*   **Ligne 599:** firewall/filter/rule: enabled=1, statetype=keep, sequence=411, action=pass, quick=1, interfacenot=0, interface=lan, direction=in, ipprotocol=inet, protocol=TCP, source_net=lan, source_not=0, destination_net=any, destination_not=0, destination_port=web_ports, disablereplyto=0, log=0, allowopts=0, nosync=0, nopfsync=0, tcpflags_any=0, description=LAN to internet - web
*   **Ligne 668:** firewall/alias: enabled=1, name=web_ports, type=port, counters=0, content=80\n443, description=HTTP and HTTPS
*   **Ligne 1155:** syslog/general: enabled=1, loglocal=1, maxpreserve=31

Je passe la main à l'agent analyse.