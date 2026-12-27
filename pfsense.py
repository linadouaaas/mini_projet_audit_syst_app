"""Lecteur pfSense (config.xml) : extraction compacte pour l'agent.

Particularités de pfSense, gérées ici :
  - une balise vide est une information (<log/> = journalisation active, <disabled/> = règle désactivée,
    <any/> = n'importe quelle source) : on écrit donc explicitement log=oui/non, disabled=oui/non ;
  - il n'y a pas de numéro de séquence : les règles s'appliquent dans l'ordre du fichier, par interface,
    la première qui correspond gagne : on écrit la position de chaque règle ;
  - les empreintes de mots de passe peuvent être remplacées par REDACTED : le test est alors impossible.
Les secrets ne sont jamais transmis au modèle."""
from lxml import etree

from opnsense import MOTS_DE_PASSE_COURANTS

BRUIT_SYSTEME = {"user", "group", "nextuid", "nextgid", "timeservers", "powerd_ac_mode", "powerd_battery_mode",
                 "powerd_normal_mode", "serialspeed", "primaryconsole", "optimization", "hn_altq_enable",
                 "earlyshellcmd", "maximumtableentries", "bogons", "disablesegmentationoffloading",
                 "disablelargereceiveoffloading", "webgui", "ssh"}
CHAMPS_REGLE = ("type", "interface", "ipprotocol", "protocol", "direction", "gateway", "descr", "tracker")


def _t(e):
    return (e.text or "").strip() if e is not None else ""


def _tags(e, ignorer=()):
    """Balises enfants : `nom=valeur`, ou `nom` seul si la balise est vide (un indicateur)."""
    out = []
    for c in e:
        if isinstance(c.tag, str) and c.tag not in ignorer:
            out.append(c.tag if len(c) == 0 and not _t(c) else f"{c.tag}={_t(c)}" if len(c) == 0 else c.tag)
    return ", ".join(out)


def _bloc(nom, e):
    """source / destination : `source(any)`, `destination(network=opt1, port=80)`."""
    return f"{nom}({_tags(e) or 'vide'})" if e is not None else f"{nom}(absent)"


def _oui_non(e, balise):
    return "oui" if e.find(balise) is not None else "non"


def _mdp(h):
    if not h:
        return "mot_de_passe=aucun"
    if "REDACTED" in h.upper():
        return "mot_de_passe=empreinte masquée dans le fichier partagé (REDACTED) : test impossible"
    if not h.startswith(("$2y$", "$2b$", "$2a$")):
        return "mot_de_passe=format d'empreinte non testé"
    try:
        import bcrypt
        devine = any(bcrypt.checkpw(p.encode(), h.encode()) for p in MOTS_DE_PASSE_COURANTS)
    except Exception:
        return "mot_de_passe=test impossible"
    return (f"mot_de_passe_courant_trouve={'OUI' if devine else 'non'} "
            f"(testé contre {len(MOTS_DE_PASSE_COURANTS)} mots de passe courants)")


def digest(chemin):
    r = etree.parse(str(chemin)).getroot()
    out = []

    def ajouter(elem, etiquette, texte):
        out.append({"ligne": elem.sourceline, "texte": f"{etiquette}: {texte}"})

    s = r.find("system")
    if s is not None:
        ajouter(s, "system", _tags(s, BRUIT_SYSTEME))
        for nom in ("webgui", "ssh"):
            if s.find(nom) is not None:
                ajouter(s.find(nom), f"system/{nom}", _tags(s.find(nom), {"dashboardcolumns", "max_procs", "ssl-certref"}))
        for u in s.findall("user"):
            h = _t(u.find("bcrypt-hash")) or _t(u.find("password"))
            champs = [f"{k}={_t(u.find(k))}" for k in ("name", "descr", "scope", "groupname") if _t(u.find(k))]
            champs += [f"droits={len(u.findall('priv'))}", f"désactivé={_oui_non(u, 'disabled')}", _mdp(h)]
            ajouter(u, "system/user", ", ".join(champs))
    for itf in r.find("interfaces") if r.find("interfaces") is not None else []:
        if isinstance(itf.tag, str):
            champs = [f"{k}={_t(itf.find(k))}" for k in ("if", "descr", "ipaddr", "subnet", "gateway") if _t(itf.find(k))]
            champs += [f"{k}={_oui_non(itf, k)}" for k in ("enable", "blockpriv", "blockbogons")]
            ajouter(itf, f"interfaces/{itf.tag}", ", ".join(champs))
    nat = r.find("nat")
    if nat is not None:
        if nat.find("outbound") is not None:
            ajouter(nat.find("outbound"), "nat/outbound", _tags(nat.find("outbound")))
        for n in nat.findall("rule"):
            champs = [f"{k}={_t(n.find(k))}" for k in ("interface", "ipprotocol", "protocol", "target", "local-port",
                                                       "descr", "associated-rule-id", "natreflection") if _t(n.find(k))]
            champs += [_bloc("source", n.find("source")), _bloc("destination", n.find("destination")),
                       f"désactivée={_oui_non(n, 'disabled')}"]
            ajouter(n, "nat/rule(redirection)", ", ".join(champs))
    regles = r.findall("filter/rule")
    total, vus = {}, {}
    for x in regles:
        cle = "floating" if x.find("floating") is not None else _t(x.find("interface"))
        total[cle] = total.get(cle, 0) + 1
    for x in regles:
        cle = "floating" if x.find("floating") is not None else _t(x.find("interface"))
        vus[cle] = vus.get(cle, 0) + 1
        champs = [f"position={vus[cle]}/{total[cle]} sur {cle}"]
        champs += [f"{k}={_t(x.find(k))}" for k in CHAMPS_REGLE if _t(x.find(k))]
        champs += [_bloc("source", x.find("source")), _bloc("destination", x.find("destination")),
                   f"log={_oui_non(x, 'log')}", f"désactivée={_oui_non(x, 'disabled')}"]
        ajouter(x, "filter/rule", ", ".join(champs))
    for a in r.findall("aliases/alias"):
        ajouter(a, "aliases/alias", ", ".join(f"{k}={_t(a.find(k))}" for k in ("name", "type", "address", "descr") if _t(a.find(k))))
    sl = r.find("syslog")
    if sl is not None:
        ajouter(sl, "syslog", _tags(sl) or "(réglages par défaut)")
    return out
