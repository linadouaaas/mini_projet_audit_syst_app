"""Partie commune aux 3 frameworks : outil, réglages, choix du jeu de données.

Deux jeux de données existent (voir JEUX_DE_DONNEES.md) :
  - opnsense (principal) : configs/, truth/, corpus/ à la racine, profil profils/opnsense.py
  - cisco (pilote)       : datasets/cisco/..., profil profils/cisco.py
Choix : variable AUDIT_DATASET, ou option --dataset cisco sur n'importe quelle commande."""
import functools
import importlib
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).parent

# Option --dataset <nom> acceptée par toutes les commandes (retirée de sys.argv avant leur lecture)
if "--dataset" in sys.argv:
    _i = sys.argv.index("--dataset")
    os.environ["AUDIT_DATASET"] = sys.argv[_i + 1]
    del sys.argv[_i:_i + 2]

# Jeux de données : « opnsense » (racine) + chaque dossier datasets/<nom> qui a un profil profils/<nom>.py
JEUX = ("opnsense",) + tuple(sorted(p.name for p in (ROOT / "datasets").iterdir()
                                    if p.is_dir() and (ROOT / "profils" / f"{p.name}.py").exists()))
DATASET = os.environ.get("AUDIT_DATASET", "opnsense")


def chemins(dataset):
    """Dossiers d'un jeu de données : data, configs, truth, corpus, results."""
    if dataset not in JEUX:
        raise ValueError(f"Jeu de données inconnu : {dataset} (choix : {', '.join(JEUX)})")
    data = ROOT if dataset == "opnsense" else ROOT / "datasets" / dataset
    resultats = ROOT / os.environ.get("RESULTS_DIR", "results" if dataset == "opnsense" else f"results_{dataset}")
    return {"data": data, "configs": data / "configs", "truth": data / "truth",
            "corpus": data / "corpus", "results": resultats}


def profil(dataset=None):
    """Module de prompts, types d'erreurs et fiches attendues du jeu de données."""
    return importlib.import_module(f"profils.{dataset or DATASET}")


P = profil(DATASET)
CH = chemins(DATASET)
CONFIGS, TRUTH, CORPUS, RESULTS = CH["configs"], CH["truth"], CH["corpus"], CH["results"]

MODEL = os.environ.get("AUDIT_MODEL", "audit-model")
BASE_URL = "http://localhost:11434"
NUM_CTX = 8192
TIMEOUT = 1800  # secondes : le CPU est lent

TOOL_CALLS = []  # rempli à chaque appel réel de l'outil (mesure de fiabilité)
RAG_CALLS = []

# Prompts et types du jeu de données choisi (les fichiers d'agents font `from audit_common import *`)
PROMPT_VERSION = P.PROMPT_VERSION
TYPES, SYSTEM, COLLECTE, ANALYSE, RAPPORT = P.TYPES, P.SYSTEM, P.COLLECTE, P.ANALYSE, P.RAPPORT
SYSTEM_RAG, BP_PAR_TYPE = P.SYSTEM_RAG, P.BP_PAR_TYPE

EXTENSIONS = (".xml", ".cfg", ".conf")


def emit(type_, **data):
    """Publie un événement réel pour l'interface web (actif seulement si AUDIT_EVENTS est défini)."""
    if os.environ.get("AUDIT_EVENTS"):
        print("@@EVENT@@" + json.dumps({"type": type_, "data": data}, ensure_ascii=False), flush=True)


def liste_configs(dataset=None):
    """Fichiers de configuration à auditer d'un jeu de données."""
    dossier = chemins(dataset or DATASET)["configs"]
    return sorted(p for p in dossier.iterdir() if p.suffix in EXTENSIONS) if dossier.is_dir() else []

def format_config(chemin):
    """Devine le format d'après le contenu : le lecteur n'est jamais choisi à la main."""
    if chemin.suffix == ".xml":
        from lxml import etree
        racine = etree.parse(str(chemin)).getroot().tag.lower()
        if racine in ("opnsense", "pfsense"):
            return racine
        raise ValueError(f"XML de format inconnu (racine <{racine}>) : écrire un lecteur {racine}.py")
    if chemin.suffix == ".conf":
        debut = chemin.read_text(encoding="utf-8", errors="replace")[:4000]
        if "FortiGate" in debut or "config system" in debut:
            return "fortigate"
    return "lignes"  # listes d'accès, une règle par ligne (jeu cisco)



def lire_regles(nom_fichier: str, dataset=None):
    """Renvoie la liste des éléments {ligne, texte}, ou None si le fichier n'existe pas."""
    chemin = chemins(dataset or DATASET)["configs"] / Path(nom_fichier).name
    if not chemin.is_file():
        return None
    lecteur = format_config(chemin)
    if lecteur != "lignes":  # un lecteur par format de pare-feu : opnsense.py, pfsense.py, fortigate.py
        return importlib.import_module(lecteur).digest(chemin)
    return [
        {"ligne": n, "texte": l.strip()}
        for n, l in enumerate(chemin.read_text(encoding="utf-8").splitlines(), 1)
        if l.strip() and not l.strip().startswith("!")
    ]


def decouper_regles(nom_fichier: str) -> str:
    """Découpe une configuration de pare-feu en éléments numérotés (JSON).

    Args:
        nom_fichier: nom du fichier de configuration, par exemple config_A.xml
    """
    TOOL_CALLS.append(nom_fichier)
    emit("tool_call", tool="decouper_regles", args={"nom_fichier": nom_fichier})
    regles = lire_regles(nom_fichier)
    if regles is None:
        emit("tool_result", tool="decouper_regles", ok=False, summary="fichier introuvable")
        return f"ERREUR : fichier {nom_fichier} introuvable"
    emit("tool_result", tool="decouper_regles", ok=True, summary=f"{len(regles)} éléments extraits")
    return json.dumps(regles, ensure_ascii=False)


# --- Suivi des étapes pour l'interface web (sans effet si AUDIT_EVENTS n'est pas défini) ---
def suivi(nom, fonction):
    """Enveloppe un nœud pour signaler son début et sa fin."""
    if not os.environ.get("AUDIT_EVENTS"):
        return fonction

    @functools.wraps(fonction)
    def enveloppe(*a, **k):
        emit("node", name=nom, status="start")
        resultat = fonction(*a, **k)
        emit("node", name=nom, status="end")
        return resultat
    return enveloppe


def fin_de(nom, suivant=None):
    """Rappel de fin de tâche (CrewAI). Renvoie None si le suivi est désactivé."""
    if not os.environ.get("AUDIT_EVENTS"):
        return None

    def rappel(_sortie):
        emit("node", name=nom, status="end")
        if suivant:
            emit("node", name=suivant, status="start")
    return rappel


async def suivre(handler):
    """Attend un agent LlamaIndex en signalant chaque agent qui prend la main."""
    if not os.environ.get("AUDIT_EVENTS"):
        return await handler
    courant = None
    async for ev in handler.stream_events():
        nom = getattr(ev, "current_agent_name", None)
        if nom and nom != courant:
            if courant:
                emit("node", name=courant, status="end")
            emit("node", name=nom, status="start")
            courant = nom
    resultat = await handler
    if courant:
        emit("node", name=courant, status="end")
    return resultat


def question(nom_fichier: str) -> str:
    return f"Audite la configuration {nom_fichier}."
