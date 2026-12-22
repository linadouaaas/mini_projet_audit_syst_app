"""File d'attente : une exécution à la fois (pour ne pas fausser les durées sur CPU)."""
import json
import os
import queue
import subprocess
import sys
import threading
import time

import audit_common as c
import bench

from . import db

FINAUX = ("done", "failed", "cancelled")
_file = queue.Queue()
_courant = {"id": None, "proc": None}
_annules = set()


def ajouter_evenement(run_id, type_, data):
    db.x("INSERT INTO events(run_id, ts, type, data) VALUES(?,?,?,?)",
         (run_id, time.time(), type_, json.dumps(data, ensure_ascii=False)))


def soumettre(kind, framework, variante, config=None, repetitions=1, dataset="opnsense"):
    n = db.q("SELECT COUNT(*) AS n FROM runs")[0]["n"] + 1
    run_id = f"run_{n:04d}"
    db.x("INSERT INTO runs(id, kind, framework, variante, config, repetitions, model, status, created, dataset) "
         "VALUES(?,?,?,?,?,?,?,?,?,?)",
         (run_id, kind, framework, variante, config, repetitions, c.MODEL, "queued", time.time(), dataset))
    ajouter_evenement(run_id, "queued", {"position": _file.qsize() + (1 if _courant["id"] else 0)})
    _file.put(run_id)
    return run_id


def annuler(run_id):
    run = db.q("SELECT status FROM runs WHERE id=?", (run_id,))
    if not run or run[0]["status"] in FINAUX:
        return False
    _annules.add(run_id)
    if _courant["id"] == run_id and _courant["proc"]:
        _courant["proc"].kill()
    return True


def evaluer(variante, config, rapport, appels_outil, dataset):
    """Compare le rapport avec la vérité terrain (si elle existe)."""
    erreurs = bench.extraire(rapport)
    out = {"json_valide": erreurs is not None, "appel_outil_ok": config in appels_outil,
           "nb_appels_outil": len(appels_outil), "nb_annoncees": len(erreurs or []), "erreurs_annoncees": erreurs or []}
    chemin = c.chemins(dataset)["truth"] / (config.rsplit(".", 1)[0] + ".json")
    if not chemin.is_file():
        out["verite_terrain"] = False
        return out
    out.update(verite_terrain=True, **bench.evaluer(variante, erreurs, json.loads(chemin.read_text())["erreurs"],
                                                    c.profil(dataset).BP_PAR_TYPE))
    return out


def _executer(run_id):
    run = db.q("SELECT * FROM runs WHERE id=?", (run_id,))[0]
    db.x("UPDATE runs SET status='running', started=? WHERE id=?", (time.time(), run_id))
    benchmark = run["kind"] == "benchmark"
    if benchmark:
        cmd = [sys.executable, "-u", "bench.py", run["framework"], run["variante"], str(run["repetitions"])]
    else:
        cmd = [sys.executable, "-u", "run_one.py", run["framework"], run["variante"], run["config"]]
    env = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONUTF8": "1", "NO_COLOR": "1",
           "AUDIT_DATASET": run["dataset"] or "opnsense"}
    proc = subprocess.Popen(cmd, cwd=c.ROOT, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                            text=True, encoding="utf-8", errors="replace", bufsize=1)
    _courant.update(id=run_id, proc=proc)
    resultat, dernieres, erreur = None, [], ""
    for ligne in proc.stdout:
        ligne = ligne.rstrip()
        if ligne.startswith("@@EVENT@@"):
            ev = json.loads(ligne[9:])
            if ev["type"] == "error":
                erreur = ev["data"].get("message", "")
            ajouter_evenement(run_id, ev["type"], ev["data"])
        elif ligne.startswith("@@RESULT@@"):
            resultat = json.loads(ligne[10:])
        elif ligne.strip():
            dernieres = (dernieres + [ligne[:300]])[-8:]
            ajouter_evenement(run_id, "log", {"line": ligne[:300]})
    proc.wait()
    _courant.update(id=None, proc=None)
    fin = time.time()
    if run_id in _annules:
        statut, erreur = "cancelled", "Annulé par l'utilisateur"
    elif benchmark and proc.returncode == 0:
        statut = "done"
    elif not benchmark and resultat:
        statut = "done"
    else:
        statut = "failed"
        erreur = erreur or " | ".join(dernieres[-3:]) or f"code de sortie {proc.returncode}"
    rapport = score = None
    duree = fin - (run["started"] or fin)
    if statut == "done" and resultat:
        rapport = resultat["report"]
        duree = resultat["duration"]
        score = json.dumps(evaluer(run["variante"], run["config"], rapport, resultat["tool_calls"],
                                   run["dataset"] or "opnsense"),
                           ensure_ascii=False)
    db.x("UPDATE runs SET status=?, finished=?, duration=?, report=?, score=?, error=? WHERE id=?",
         (statut, fin, duree, rapport, score, erreur, run_id))


def _boucle():
    while True:
        run_id = _file.get()
        statut = db.q("SELECT status FROM runs WHERE id=?", (run_id,))[0]["status"]
        if run_id in _annules or statut != "queued":
            db.x("UPDATE runs SET status='cancelled', finished=?, error='Annulé avant le départ' WHERE id=?",
                 (time.time(), run_id))
            continue
        try:
            _executer(run_id)
        except Exception as e:  # le serveur ne doit jamais s'arrêter à cause d'une exécution
            db.x("UPDATE runs SET status='failed', finished=?, error=? WHERE id=?",
                 (time.time(), f"{type(e).__name__}: {e}"[:300], run_id))


def demarrer():
    db.init()
    threading.Thread(target=_boucle, daemon=True).start()
