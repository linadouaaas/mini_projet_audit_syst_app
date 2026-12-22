"""Lance UN audit et publie ses étapes réelles (utilisé par l'interface web).
À la main : python run_one.py langgraph single config_A.xml [--dataset cisco]"""
import importlib
import json
import os
import sys
import time

os.environ["AUDIT_EVENTS"] = "1"
import audit_common as c  # noqa: E402
from audit_common import emit  # noqa: E402
from bench import PREFIXE, prechauffer  # noqa: E402


def main():
    fw, var, cfg = sys.argv[1:4]
    module = importlib.import_module(f"{PREFIXE[var]}_{fw}")
    emit("start", framework=fw, variante=var, config=cfg, model=c.MODEL, dataset=c.DATASET, prompts=c.PROMPT_VERSION)
    try:
        emit("phase", name="warmup", summary="Chargement du modèle en mémoire")
        prechauffer()
        if var == "rag":
            emit("phase", name="index", summary="Construction de l'index du corpus")
            module._get_retriever()
    except Exception as e:
        emit("error", message=f"{type(e).__name__}: {e}"[:500])
        sys.exit(1)
    emit("phase", name="run", summary="Exécution de l'agent")
    debut = time.perf_counter()
    if var == "multi":
        emit("node", name="collecte", status="start")
    else:
        emit("node", name="agent", status="start")
    try:
        rapport = module.run(cfg)
    except Exception as e:
        emit("error", message=f"{type(e).__name__}: {e}"[:500])
        sys.exit(1)
    duree = round(time.perf_counter() - debut, 1)
    if var != "multi":
        emit("node", name="agent", status="end")
    print("@@RESULT@@" + json.dumps({"report": rapport, "duration": duree,
                                      "tool_calls": c.TOOL_CALLS, "rag_calls": c.RAG_CALLS},
                                     ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
