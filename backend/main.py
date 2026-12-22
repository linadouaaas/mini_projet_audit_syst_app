"""API du tableau de bord. Lancer depuis la racine du projet :
python -m uvicorn backend.main:app --port 8000"""
import csv
import importlib.metadata as md
import importlib.util
import json
import re
import statistics as st
import time
import urllib.request
from collections import defaultdict

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

import audit_common as c

from . import architectures, db, jobs

app = FastAPI(title="Firewall AI Auditor")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
                   allow_methods=["*"], allow_headers=["*"])
FRAMEWORKS = {"langgraph": "langgraph", "crewai": "crewai", "llamaindex": "llama_index.core"}
VARIANTES = {"single", "multi", "rag"}
def _ds(dataset):
    try:
        return c.chemins(dataset)
    except ValueError as e:
        raise HTTPException(422, str(e))


NOM_CFG = re.compile(r"^[A-Za-z0-9_-]{1,40}\.(cfg|xml|conf)$")


@app.on_event("startup")
def demarrage():
    jobs.demarrer()


def _config_existe(nom, dataset="opnsense"):
    if not NOM_CFG.match(nom) or not (_ds(dataset)["configs"] / nom).is_file():
        raise HTTPException(404, "Configuration introuvable")


def _valider(framework, variante):
    if framework not in FRAMEWORKS or variante not in VARIANTES:
        raise HTTPException(422, "Framework ou variante inconnus")
    if variante == "rag" and framework != "llamaindex":
        raise HTTPException(422, "La version RAG n'existe qu'avec LlamaIndex")


# ---------- état ----------
@app.get("/api/status")
def status(dataset: str = "opnsense"):
    _ds(dataset)
    try:
        with urllib.request.urlopen(f"{c.BASE_URL}/api/tags", timeout=2) as r:
            modeles = [m["name"] for m in json.load(r)["models"]]
        ollama = True
    except Exception:
        modeles, ollama = [], False
    frameworks = {}
    for nom, module in FRAMEWORKS.items():
        try:
            frameworks[nom] = {"installe": importlib.util.find_spec(module) is not None,
                               "version": md.version(nom if nom != "llamaindex" else "llama-index-core")}
        except Exception:
            frameworks[nom] = {"installe": False, "version": None}
    runs = db.q("SELECT status, duration FROM runs WHERE kind='audit' AND dataset=?", (dataset,))
    durees = [r["duration"] for r in runs if r["status"] == "done" and r["duration"]]
    return {"ollama": ollama, "modele": c.MODEL, "modele_present": any(m.startswith(c.MODEL) for m in modeles),
            "modeles": modeles, "frameworks": frameworks,
            "configs": len(c.liste_configs(dataset)), "jeux": list(c.JEUX), "dataset": dataset,
            "executions": len(runs), "reussies": sum(r["status"] == "done" for r in runs),
            "echecs": sum(r["status"] == "failed" for r in runs),
            "duree_mediane": round(st.median(durees), 1) if durees else None}


# ---------- configurations ----------
@app.get("/api/configs")
def configs(dataset: str = "opnsense"):
    out = []
    for p in c.liste_configs(dataset):
        verite = _ds(dataset)["truth"] / f"{p.stem}.json"
        out.append({"name": p.name, "lignes": len(p.read_text(encoding="utf-8").splitlines()),
                    "regles": len(c.lire_regles(p.name, dataset)), "verite_terrain": verite.is_file(),
                    "erreurs_attendues": len(json.loads(verite.read_text())["erreurs"]) if verite.is_file() else None})
    return out


@app.get("/api/configs/{nom}")
def config(nom: str, dataset: str = "opnsense"):
    _config_existe(nom, dataset)
    verite = _ds(dataset)["truth"] / (nom.rsplit(".", 1)[0] + ".json")
    return {"name": nom, "content": (_ds(dataset)["configs"] / nom).read_text(encoding="utf-8"),
            "rules": c.lire_regles(nom, dataset),
            "truth": json.loads(verite.read_text())["erreurs"] if verite.is_file() else None}


class NouvelleConfig(BaseModel):
    dataset: str = "opnsense"
    name: str
    content: str
    truth: list[dict] | None = None


@app.post("/api/configs")
def ajouter_config(body: NouvelleConfig):
    # Le contenu est une donnée : on l'écrit dans un fichier, on ne l'exécute jamais.
    if not NOM_CFG.match(body.name) or len(body.content) > 200_000:
        raise HTTPException(422, "Nom invalide (lettres, chiffres, _ et -, extension .cfg) ou fichier trop gros")
    dossiers = _ds(body.dataset)
    if (dossiers["configs"] / body.name).exists():
        raise HTTPException(409, "Ce nom existe déjà")
    if body.truth is not None:
        try:
            verite = [{k: str(e[k]) for k in ("type", "element", "gravite") if e.get(k)} for e in body.truth]
            assert all("type" in e for e in verite)
        except Exception:
            raise HTTPException(422, "Vérité terrain invalide : liste de {type, element?, gravite?}")
        (dossiers["truth"] / f"{body.name.rsplit('.', 1)[0]}.json").write_text(json.dumps({"erreurs": verite}), encoding="utf-8")
    dossiers["configs"].mkdir(parents=True, exist_ok=True)
    dossiers["truth"].mkdir(parents=True, exist_ok=True)
    (dossiers["configs"] / body.name).write_text(body.content, encoding="utf-8")
    return {"ok": True}


# ---------- exécutions ----------
class Demande(BaseModel):
    dataset: str = "opnsense"
    framework: str
    variante: str
    config: str | None = None
    repetitions: int = 1


@app.post("/api/runs")
def lancer(d: Demande):
    _valider(d.framework, d.variante)
    _config_existe(d.config or "", d.dataset)
    return {"id": jobs.soumettre("audit", d.framework, d.variante, d.config, 1, d.dataset)}


@app.post("/api/benchmarks")
def lancer_benchmark(d: Demande):
    """Benchmark officiel : toutes les configurations, résultats ajoutés à results/mesures.csv."""
    _valider(d.framework, d.variante)
    if not 1 <= d.repetitions <= 10:
        raise HTTPException(422, "Répétitions entre 1 et 10")
    _ds(d.dataset)
    return {"id": jobs.soumettre("benchmark", d.framework, d.variante, None, d.repetitions, d.dataset)}


@app.get("/api/runs")
def liste(dataset: str = "opnsense"):
    return db.q("SELECT id, kind, framework, variante, config, repetitions, status, created, duration, score, dataset "
                "FROM runs WHERE dataset=? ORDER BY created DESC LIMIT 200", (dataset,))


@app.get("/api/runs/{rid}")
def detail(rid: str):
    r = db.q("SELECT * FROM runs WHERE id=?", (rid,))
    if not r:
        raise HTTPException(404, "Exécution introuvable")
    r = r[0]
    r["score"] = json.loads(r["score"]) if r["score"] else None
    return r


@app.post("/api/runs/{rid}/cancel")
def annuler(rid: str):
    return {"annule": jobs.annuler(rid)}


@app.get("/api/runs/{rid}/events")
def evenements(rid: str, after: int = 0):
    """Flux d'événements en direct (Server-Sent Events)."""
    if not db.q("SELECT 1 FROM runs WHERE id=?", (rid,)):
        raise HTTPException(404, "Exécution introuvable")

    def flux():
        dernier, vide = after, 0
        while True:
            statut = db.q("SELECT status FROM runs WHERE id=?", (rid,))[0]["status"]
            lignes = db.q("SELECT * FROM events WHERE run_id=? AND id>? ORDER BY id", (rid, dernier))
            for e in lignes:
                dernier = e["id"]
                yield "data: " + json.dumps({"id": e["id"], "ts": e["ts"], "type": e["type"],
                                             "data": json.loads(e["data"])}, ensure_ascii=False) + "\n\n"
            if statut in jobs.FINAUX and not lignes:
                yield "event: end\ndata: {}\n\n"
                return
            vide = 0 if lignes else vide + 1
            if vide % 30 == 29:
                yield ": ping\n\n"
            time.sleep(0.5)
    return StreamingResponse(flux(), media_type="text/event-stream",
                             headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"})


# ---------- comparaison ----------
@app.get("/api/comparison")
def comparaison(dataset: str = "opnsense"):
    fichier = _ds(dataset)["results"] / "mesures.csv"
    if not fichier.is_file():
        return []
    groupes = defaultdict(list)
    for l in csv.DictReader(fichier.open(encoding="utf-8")):
        groupes[(l["framework"], l["variante"])].append(l)
    out = []
    for (fw, var), ls in sorted(groupes.items()):
        n = len(ls)
        out.append({"framework": fw, "variante": var, "essais": n,
                    "f1": round(st.mean(float(l["f1"]) for l in ls), 2),
                    "precision": round(st.mean(float(l["precision"]) for l in ls), 2),
                    "rappel": round(st.mean(float(l["rappel"]) for l in ls), 2),
                    "appel_outil_ok": round(sum(l["bon_argument"] == "True" for l in ls) / n, 2),
                    "json_valide": round(sum(l["json_valide"] == "True" for l in ls) / n, 2),
                    "exceptions": round(sum(bool(l["exception"]) for l in ls) / n, 2),
                    "duree_mediane": round(st.median(float(l["duree_s"]) for l in ls), 1)})
    return out


# ---------- schémas et RAG ----------
@app.get("/api/architectures")
def schemas():
    return architectures.toutes()


@app.get("/api/corpus")
def corpus(dataset: str = "opnsense"):
    return [{"id": p.stem, "text": p.read_text(encoding="utf-8")} for p in sorted(_ds(dataset)["corpus"].glob("*.md"))]


class Recherche(BaseModel):
    question: str
    dataset: str = "opnsense"


@app.post("/api/rag/search")
def recherche(d: Recherche):
    try:
        import rag_llamaindex
        fiches = rag_llamaindex.chercher(d.question[:300], d.dataset)
    except Exception as e:
        raise HTTPException(500, f"Recherche impossible (Ollama et nomic-embed-text sont-ils prêts ?) : {e}")
    return {"fiches": fiches}


# ---------- site compilé (mode démonstration : une seule commande) ----------
DIST = c.ROOT / "frontend" / "dist"
if DIST.is_dir():
    app.mount("/assets", StaticFiles(directory=DIST / "assets"), name="assets")

    @app.get("/{chemin:path}")
    def site(chemin: str):
        if chemin.startswith("api/"):
            raise HTTPException(404, "Route inconnue")
        fichier = (DIST / chemin).resolve()
        if chemin and fichier.is_file() and fichier.is_relative_to(DIST.resolve()):
            return FileResponse(fichier)
        return FileResponse(DIST / "index.html")  # le routeur React gère les adresses internes
