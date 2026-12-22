"""Extraction compacte d'une configuration OPNsense (config.xml) pour l'agent.

Le fichier complet fait environ 1300 lignes : trop long pour le contexte d'un petit modèle.
On ne garde que les éléments utiles à l'audit : système, comptes, interfaces, NAT, règles,
alias, journalisation. Les champs vides sont omis. Les secrets (hachages, clés, certificats)
ne sont jamais transmis au modèle."""
from lxml import etree

# Mots de passe courants testés par l'outil (le modèle ne sait pas vérifier un hachage)
MOTS_DE_PASSE_COURANTS = ["opnsense", "admin", "root", "password", "1234", "12345", "123456",
                          "12345678", "changeme", "pfsense", "toor", "letmein", "azerty"]
IGNORER_SYSTEME = {"group", "user", "firmware", "language", "primaryconsole", "secondaryconsole",
                   "serialspeed", "serialusb", "powerd_ac_mode", "powerd_battery_mode",
                   "powerd_normal_mode", "timeservers", "dnsallowoverride_exclude"}
SECRETS = {"password", "prv", "crt", "authorizedkeys", "otp_seed", "apikeys", "dashboard", "created", "updated"}


def _txt(e):
    return (e.text or "").strip()


def _feuilles(e, ignorer=()):
    """Valeurs non vides des enfants directs ; les petits sous-blocs sont aplatis."""
    out = []
    for ch in e:
        if not isinstance(ch.tag, str) or ch.tag in ignorer or ch.tag in SECRETS:
            continue
        if len(ch) == 0:
            if _txt(ch):
                out.append(f"{ch.tag}={_txt(ch)}")
        else:
            sous = [f"{s.tag}={_txt(s)}" for s in ch if isinstance(s.tag, str) and len(s) == 0 and _txt(s)]
            if sous:
                out.append(f"{ch.tag}(" + ", ".join(sous) + ")")
    return ", ".join(out)


def _mot_de_passe(utilisateur):
    h = _txt(utilisateur.find("password")) if utilisateur.find("password") is not None else ""
    if not h:
        return "mot_de_passe=aucun"
    if not h.startswith(("$2y$", "$2b$", "$2a$")):
        return "mot_de_passe=format de hachage non testé"
    try:
        import bcrypt
        devine = any(bcrypt.checkpw(p.encode(), h.encode()) for p in MOTS_DE_PASSE_COURANTS)
    except Exception:
        return "mot_de_passe=test impossible"
    return (f"mot_de_passe_courant_trouve={'OUI' if devine else 'non'} "
            f"(testé contre {len(MOTS_DE_PASSE_COURANTS)} mots de passe courants)")


def digest(chemin):
    """Renvoie une liste de {ligne, texte} : un élément utile par ligne."""
    racine = etree.parse(str(chemin)).getroot()
    out = []

    def ajouter(elem, etiquette, extra=""):
        texte = ", ".join(x for x in (_feuilles(elem), extra) if x)
        out.append({"ligne": elem.sourceline, "texte": f"{etiquette}: {texte}" if texte else f"{etiquette}: (vide)"})

    systeme = racine.find("system")
    if systeme is not None:
        feuilles_sys = [c for c in systeme if isinstance(c.tag, str)]
        reste = ", ".join(x for x in (
            _feuilles(systeme, IGNORER_SYSTEME | {c.tag for c in feuilles_sys if c.tag.startswith("dns") and c.tag.endswith("gw")}),) if x)
        out.append({"ligne": systeme.sourceline, "texte": f"system: {reste}"})
        for g in systeme.findall("group"):
            ajouter(g, "system/group")
        for u in systeme.findall("user"):
            cles = []
            if u.find("authorizedkeys") is not None and _txt(u.find("authorizedkeys")):
                cles.append("cle_ssh_presente=oui")
            cles.append(_mot_de_passe(u))
            ajouter(u, "system/user", ", ".join(cles))
    for itf in racine.find("interfaces") if racine.find("interfaces") is not None else []:
        if isinstance(itf.tag, str):
            ajouter(itf, f"interfaces/{itf.tag}")
    syslog_ancien = racine.find("syslog")  # réglages de journalisation (liste « logging settings » du sujet)
    if syslog_ancien is not None:
        ajouter(syslog_ancien, "syslog")
    nat = racine.find("nat")
    if nat is not None:
        if nat.find("outbound") is not None:
            ajouter(nat.find("outbound"), "nat/outbound")
        for r in sorted(nat.findall("rule"), key=lambda x: _txt(x.find("sequence")) or "0"):
            ajouter(r, "nat/rule(redirection)")
    legacy = racine.find("filter")
    if legacy is not None and len(legacy):
        for r in legacy:
            ajouter(r, "filter(ancien format)")
    flt = racine.find("OPNsense/Firewall/Filter")
    if flt is not None:
        if flt.find("general") is not None:
            ajouter(flt.find("general"), "firewall/filter/general")
        regles = flt.findall("rules/rule")
        for r in sorted(regles, key=lambda x: int(_txt(x.find("sequence")) or 0) if _txt(x.find("sequence")).isdigit() else 0):
            ajouter(r, "firewall/filter/rule")
    alias = racine.find("OPNsense/Firewall/Alias")
    if alias is not None:
        for a in alias.iter("alias"):
            ajouter(a, "firewall/alias")
    syslog = racine.find("OPNsense/Syslog")
    if syslog is not None:
        for e in syslog.iter():
            if isinstance(e.tag, str) and e is not syslog and len(e) and any(len(c) == 0 for c in e):
                ajouter(e, f"syslog/{e.tag}")
    return out
