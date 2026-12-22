"""Lit results/mesures.csv et grille_manuelle.json, écrit results/synthese.md."""
import csv
import json
import statistics as st
from collections import defaultdict

import audit_common as c

FW = ["langgraph", "crewai", "llamaindex"]
POIDS = {"justesse": 25, "outils": 20, "multi_agents": 15, "temps": 10, "traces": 10,
         "support_rag": 10, "prise_en_main": 5, "lignes": 5}
FICHIERS = {"single": "agent_{}.py", "multi": "multi_{}.py", "rag": "rag_{}.py"}


def loc(fichier):
    p = c.ROOT / fichier
    if not p.exists():
        return None
    # Les lignes de suivi pour l'interface web (emit, callback=fin_de) ne comptent pas
    return sum(1 for l in p.read_text(encoding="utf-8").splitlines()
               if l.strip() and not l.strip().startswith(("#", "emit(", "callback=fin_de")))


def main():
    lignes = list(csv.DictReader((c.RESULTS / "mesures.csv").open(encoding="utf-8")))
    groupes = defaultdict(list)
    for l in lignes:
        groupes[(l["framework"], l["variante"])].append(l)
    out = ["# Synthèse des mesures", "",
           "| Framework | Variante | Essais | F1 moyen | Appel d'outil OK | JSON valide | Exceptions | Durée médiane (s) | Lignes de code |",
           "|---|---|---|---|---|---|---|---|---|"]
    stats = {}
    for (fw, var), ls in sorted(groupes.items()):
        n = len(ls)
        f1 = st.mean(float(l["f1"]) for l in ls)
        outil = sum(l["bon_argument"] == "True" for l in ls) / n
        js = sum(l["json_valide"] == "True" for l in ls) / n
        exc = sum(bool(l["exception"]) for l in ls) / n
        dur = st.median(float(l["duree_s"]) for l in ls)
        nloc = loc(FICHIERS[var].format(fw) if var != "rag" else f"rag_{fw}.py")
        stats[(fw, var)] = dict(f1=f1, outil=outil, dur=dur, loc=nloc)
        out.append(f"| {fw} | {var} | {n} | {f1:.2f} | {outil:.0%} | {js:.0%} | {exc:.0%} | {dur:.0f} | {nloc} |")

    # Notes automatiques (0 à 5), calculées sur single + multi
    auto = {}
    for fw in FW:
        v = [stats[(fw, x)] for x in ("single", "multi") if (fw, x) in stats]
        if v:
            auto[fw] = dict(justesse=5 * st.mean(s["f1"] for s in v),
                            outils=5 * st.mean(s["outil"] for s in v),
                            dur=st.mean(s["dur"] for s in v),
                            loc=st.mean(s["loc"] for s in v if s["loc"]))
    if auto:
        dmin = min(a["dur"] for a in auto.values())
        lmin = min(a["loc"] for a in auto.values())
        for a in auto.values():
            a["temps"] = 5 * max(dmin, 0.1) / max(a["dur"], 0.1)
            a["lignes"] = 5 * lmin / a["loc"]
    manuel = json.loads((c.ROOT / "grille_manuelle.json").read_text(encoding="utf-8"))
    out += ["", "# Grille notée (0 à 5)", "", "| Critère | Poids | " + " | ".join(FW) + " |",
            "|---|---|" + "---|" * len(FW)]
    totaux = dict.fromkeys(FW, 0.0)
    complet = dict.fromkeys(FW, True)
    for crit, poids in POIDS.items():
        cells = []
        for fw in FW:
            note = auto.get(fw, {}).get(crit) if crit in auto.get(fw, {}) else (
                manuel.get(crit, {}).get(fw))
            if note is None:
                complet[fw] = False
                cells.append("?")
            else:
                totaux[fw] += note * poids / 5
                cells.append(f"{note:.1f}")
        out.append(f"| {crit} | {poids} % | " + " | ".join(cells) + " |")
    out.append("| **Total /100** | | " + " | ".join(
        f"**{totaux[fw]:.0f}**" + ("" if complet[fw] else " (incomplet)") for fw in FW) + " |")
    (c.RESULTS / "synthese.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
