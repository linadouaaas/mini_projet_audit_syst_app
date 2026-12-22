"""Usage : python bench.py <framework> <variante> [répétitions] [--dataset cisco]
framework : langgraph | crewai | llamaindex      variante : single | multi | rag
Jeu de données : opnsense (par défaut) ou cisco."""
import csv
import importlib
import json
import re
import sys
import time
import urllib.request
from datetime import datetime

import audit_common as c

PREFIXE = {"single": "agent", "multi": "multi", "rag": "rag"}
COLONNES = ["date", "dataset", "prompt_version", "framework", "variante", "config", "essai", "duree_s",
            "appels_outil", "bon_argument", "appels_rag", "json_valide", "nb_annoncees", "precision", "rappel",
            "f1", "element_ok", "gravite_ok", "bp_ok", "exception"]


def prechauffer():
    """Charge le modèle en mémoire avant les mesures (ne pas compter ce temps)."""
    req = urllib.request.Request(
        f"{c.BASE_URL}/api/generate", method="POST",
        data=json.dumps({"model": c.MODEL, "prompt": "ok", "stream": False,
                         "options": {"num_predict": 1}}).encode())
    urllib.request.urlopen(req, timeout=c.TIMEOUT).read()


def extraire(rapport):
    """Renvoie la liste des erreurs annoncées (dicts), ou None si le JSON est absent ou invalide."""
    blocs = re.findall(r"```json\s*(.*?)```", rapport, re.S)
    try:
        liste = json.loads(blocs[-1])["erreurs"]
        return [{"type": str(e["type"]), "ligne": int(e["ligne"]) if str(e.get("ligne", "")).isdigit() else None,
                 "element": str(e.get("element") or ""), "gravite": str(e.get("gravite") or "").lower(),
                 "bp": e.get("bp")} for e in liste]
    except (IndexError, KeyError, ValueError, TypeError, AttributeError):
        return None


def score(trouve, attendu):
    vp = len(trouve & attendu)
    p = vp / len(trouve) if trouve else float(not attendu)
    r = vp / len(attendu) if attendu else 1.0
    return round(p, 2), round(r, 2), round(2 * p * r / (p + r), 2) if p + r else 0.0


def evaluer(variante, erreurs, verite, bp_par_type=None):
    """Compare les erreurs annoncées à la vérité terrain.
    Si la vérité terrain donne des numéros de ligne (jeu cisco), on compare (ligne, type) ;
    sinon (jeu opnsense, une erreur par fichier), on compare les types."""
    bp_par_type = bp_par_type or c.BP_PAR_TYPE
    par_ligne = any("ligne" in t for t in verite)
    cle = (lambda e: (e.get("ligne"), e["type"])) if par_ligne else (lambda e: e["type"])
    attendu = {cle(t) for t in verite}
    trouve = {cle(e) for e in erreurs or []}
    p, r, f1 = score(trouve, attendu) if erreurs is not None else (0, 0, 0)

    def part(champ, comparer):  # part des erreurs attendues dont le champ est correct ("" si non fourni)
        a_tester = [t for t in verite if t.get(champ)]
        if not a_tester:
            return ""
        return round(sum(any(cle(e) == cle(t) and comparer(t[champ], e) for e in erreurs or [])
                         for t in a_tester) / len(a_tester), 2)

    out = {"precision": p, "rappel": r, "f1": f1,
           # « bonne section XML » : la vérité terrain donne `sections` (mots-clés du chemin) ou, à défaut, `element`
           "element_ok": part("sections", lambda v, e: any(s in e["element"].lower() for s in v))
           if any(t.get("sections") for t in verite)
           else part("element", lambda v, e: str(v).lower() in e["element"].lower()),
           "gravite_ok": part("gravite", lambda v, e: str(v).lower() == e["gravite"]),
           "bp_ok": "", "correctes": sorted(map(str, trouve & attendu)),
           "manquantes": sorted(map(str, attendu - trouve)), "en_trop": sorted(map(str, trouve - attendu))}
    if variante == "rag" and attendu:
        out["bp_ok"] = round(sum(any(cle(e) == cle(t) and e["bp"] == bp_par_type.get(t["type"])
                                     for e in erreurs or []) for t in verite) / len(verite), 2)
    return out


def preparer_csv(fichier):
    """Met à jour un ancien fichier de mesures (colonnes manquantes ajoutées) ; refuse un mélange de jeux."""
    if not fichier.is_file():
        return
    with fichier.open(encoding="utf-8") as f:
        lecteur = csv.DictReader(f)
        entetes, lignes = lecteur.fieldnames or [], list(lecteur)
    if entetes == COLONNES:
        return
    if c.DATASET == "opnsense" and any(str(l.get("config", "")).endswith((".cfg", ".conf")) for l in lignes):
        sys.exit(f"ARRÊT : {fichier} contient d'anciennes mesures sur des fichiers .cfg (jeu cisco).\n"
                 f"Déplacez le dossier results/ vers results_cisco/ puis relancez (voir JEUX_DE_DONNEES.md).")
    fichier.with_suffix(".csv.bak").write_text(fichier.read_text(encoding="utf-8"), encoding="utf-8")
    with fichier.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLONNES)
        w.writeheader()
        for l in lignes:
            w.writerow({k: l.get(k, "") for k in COLONNES} | {"dataset": l.get("dataset") or c.DATASET,
                                                              "prompt_version": l.get("prompt_version") or "ancien"})
    print(f"Ancien format migré ({len(lignes)} lignes, copie : {fichier.with_suffix('.csv.bak').name})")


def main():
    nom, variante = sys.argv[1], sys.argv[2]
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    module = importlib.import_module(f"{PREFIXE[variante]}_{nom}")
    c.RESULTS.mkdir(exist_ok=True)
    fichier_csv = c.RESULTS / "mesures.csv"
    preparer_csv(fichier_csv)
    print(f"Jeu de données : {c.DATASET} | prompts : {c.PROMPT_VERSION} | résultats : {c.RESULTS.name}/")
    prechauffer()
    if variante == "rag":  # construire l'index avant de chronométrer
        module._get_retriever()
    for cfg in c.liste_configs():
        fichier_verite = c.TRUTH / f"{cfg.stem}.json"
        if not fichier_verite.is_file():
            print(f"IGNORÉ : {fichier_verite.name} manquant (réponse attendue à demander aux auteurs)")
            continue
        verite = json.loads(fichier_verite.read_text())["erreurs"]
        for essai in range(1, n + 1):
            c.TOOL_CALLS.clear()
            c.RAG_CALLS.clear()
            debut, exception, rapport = time.perf_counter(), "", ""
            try:
                rapport = module.run(cfg.name)
            except Exception as e:  # un échec est un résultat : on l'enregistre
                exception = f"{type(e).__name__}: {e}"[:200]
            duree = round(time.perf_counter() - debut, 1)
            erreurs = extraire(rapport)
            ev = evaluer(variante, erreurs, verite)
            ligne = {
                "date": datetime.now().isoformat(timespec="seconds"), "dataset": c.DATASET,
                "prompt_version": c.PROMPT_VERSION, "framework": nom, "variante": variante,
                "config": cfg.name, "essai": essai, "duree_s": duree, "appels_outil": len(c.TOOL_CALLS),
                "bon_argument": cfg.name in c.TOOL_CALLS, "appels_rag": len(c.RAG_CALLS),
                "json_valide": erreurs is not None, "nb_annoncees": len(erreurs or []),
                "precision": ev["precision"], "rappel": ev["rappel"], "f1": ev["f1"],
                "element_ok": ev["element_ok"], "gravite_ok": ev["gravite_ok"], "bp_ok": ev["bp_ok"],
                "exception": exception,
            }
            nouveau = not fichier_csv.exists()
            with fichier_csv.open("a", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=COLONNES)
                if nouveau:
                    w.writeheader()
                w.writerow(ligne)
            (c.RESULTS / f"{nom}_{variante}_{cfg.stem}_{essai}_{int(time.time())}.md").write_text(
                rapport or exception, encoding="utf-8")
            print(ligne)


if __name__ == "__main__":
    main()
