"""Découpe le fichier de réponses des auteurs (un JSON, une clé par configuration) en truth/<nom>.json.
Usage : python importer_verite.py docs/reponses_auteurs.json [--dataset opnsense]
Ajoute `sections` (mots-clés du chemin XML) pour mesurer « bonne section XML »."""
import json
import re
import sys
from pathlib import Path

import audit_common as c


def deduire_sections(element):
    s = element.lower()
    sections = []
    if "firewall/filter" in s or "règle" in s:
        sections.append("firewall/filter")
    if "webgui" in s:
        sections.append("webgui")
    if re.search(r"(^|[^a-z])nat([^a-z]|$)", s):
        sections.append("nat")
    if "syslog" in s:
        sections.append("syslog")
    if "system/user" in s or "/user" in s:
        sections.append("system/user")
    return sections


source = Path(sys.argv[1])
donnees = json.loads(source.read_text(encoding="utf-8"))
c.TRUTH.mkdir(exist_ok=True)
for nom, rep in donnees.items():
    erreurs = []
    for e in rep["erreurs"]:
        if e["type"] not in c.BP_PAR_TYPE:
            print(f"ATTENTION {nom} : type inconnu « {e['type']} » (ajoutez-le à profils/{c.DATASET}.py)")
        erreurs.append({**e, "sections": deduire_sections(e.get("element", ""))})
    cible = c.TRUTH / f"{Path(nom).stem}.json"
    cible.write_text(json.dumps({"erreurs": erreurs}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{cible.name}: {[(e['type'], e['sections']) for e in erreurs]}")
