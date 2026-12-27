"""Lecteur FortiGate (FortiOS, fichier texte .conf) : extraction compacte pour l'agent.

Particularités de FortiOS, gérées ici :
  - les politiques s'appliquent dans l'ordre du fichier (pas par numéro) : on écrit la position ;
  - une politique sans « set action » est une politique de REFUS (valeur par défaut non écrite) ;
  - une ligne absente est une information : on écrit ABSENT (journalisation, mot de passe, services d'administration) ;
  - les secrets (mots de passe, clés) ne sont jamais transmis au modèle."""
import shlex

SECRETS = ("password", "passwd", "psksecret", "secret", "community", "token", "private-key")


def _valeur(brut):
    try:
        return ",".join(shlex.split(brut))
    except ValueError:
        return brut.strip('"')


def analyser(lignes):
    """Transforme le texte FortiOS en blocs : {nom, ligne, sets, entrees:[{id, ligne, sets, unsets, sous}]}."""
    haut, pile = [], []
    for n, l in enumerate(lignes, 1):
        s = l.strip()
        if not s or s.startswith("#"):
            continue
        courant = pile[-1][1] if pile else None
        if s.startswith("config "):
            bloc = {"nom": s[7:].strip(), "ligne": n, "sets": {}, "entrees": []}
            (courant["sous"] if courant is not None and pile[-1][0] == "entree" else haut).append(bloc)
            pile.append(("bloc", bloc))
        elif s.startswith("edit "):
            e = {"id": s[5:].strip().strip('"'), "ligne": n, "sets": {}, "unsets": [], "sous": []}
            courant["entrees"].append(e)
            pile.append(("entree", e))
        elif s == "next" and pile and pile[-1][0] == "entree":
            pile.pop()
        elif s == "end" and pile:
            pile.pop()
        elif s.startswith("set ") and courant is not None:
            _, cle, *reste = s.split(None, 2)
            courant["sets"][cle] = _valeur(reste[0]) if reste else ""
        elif s.startswith("unset ") and courant is not None and pile[-1][0] == "entree":
            courant["unsets"].append(s[6:].strip())
    return haut


def _champs(sets, ignorer=()):
    return [f"{k}={'<masqué>' if any(x in k for x in SECRETS) else v}" for k, v in sets.items() if k not in ignorer]


def digest(chemin):
    texte = open(chemin, encoding="utf-8", errors="replace").read().splitlines()
    out = []
    for bloc in analyser(texte):
        nom = bloc["nom"]
        if not bloc["entrees"]:
            out.append({"ligne": bloc["ligne"], "texte": f"{nom}: " + ", ".join(_champs(bloc["sets"]))})
            continue
        total = len(bloc["entrees"])
        for pos, e in enumerate(bloc["entrees"], 1):
            s, champs = e["sets"], []
            if nom == "firewall policy":
                champs.append(f"position={pos}/{total}")
                champs.append(f"id={e['id']}")
                champs += _champs(s, {"action", "logtraffic"})
                champs.append(f"action={s['action']}" if "action" in s else "action=ABSENT (politique de REFUS)")
                champs.append(f"logtraffic={s['logtraffic']}" if "logtraffic" in s else "logtraffic=ABSENT")
            elif nom == "system admin":
                champs.append(f"nom={e['id']}")
                champs += _champs(s, {"password"})
                champs.append("mot_de_passe=présent (valeur non transmise)" if "password" in s else "mot_de_passe=ABSENT")
            elif nom == "system interface":
                champs.append(f"nom={e['id']}")
                champs += _champs(s, {"vdom", "snmp-index", "allowaccess"})
                champs.append(f"allowaccess={s['allowaccess']}" if "allowaccess" in s else "allowaccess=ABSENT (aucun service d'administration)")
            else:
                champs.append(f"id={e['id']}")
                champs += _champs(s)
            if e["unsets"]:
                champs.append("unset " + ", ".join(e["unsets"]))
            out.append({"ligne": e["ligne"], "texte": f"{nom}: " + ", ".join(champs)})
    return out
