"""Description des architectures affichées par l'interface (nœuds, liens, fichiers Python).
Les identifiants de nœuds (agent, collecte, analyse, rapport, tool_parser, tool_rag) sont ceux
des événements réels émis pendant l'exécution : ils servent à allumer le bon nœud en direct."""

FICHIERS = {
    ("langgraph", "single"): ("agent_langgraph.py", "run → create_agent(llm, tools=[decouper_regles])"),
    ("crewai", "single"): ("agent_crewai.py", "run → Agent + Task + Crew.kickoff()"),
    ("llamaindex", "single"): ("agent_llamaindex.py", "_run → FunctionAgent.run()"),
    ("langgraph", "multi"): ("multi_langgraph.py", "run → StateGraph (3 nœuds, 4 arêtes)"),
    ("crewai", "multi"): ("multi_crewai.py", "run → 3 Agent, 3 Task (context=[...]), Process.sequential"),
    ("llamaindex", "multi"): ("multi_llamaindex.py", "_run → AgentWorkflow (can_handoff_to)"),
    ("llamaindex", "rag"): ("rag_llamaindex.py", "_run → FunctionAgent + 2 outils + VectorStoreIndex"),
}
LIEN = {
    "langgraph": "Les agents sont des nœuds d'un graphe : l'ordre est fixé par le programme (add_edge).",
    "crewai": "Les agents sont des rôles ; les tâches s'enchaînent et se passent leur résultat (context).",
    "llamaindex": "Les agents se passent la main avec un outil de passation que le modèle doit appeler.",
}
TITRES = {"single": "Agent unique (boucle ReAct)", "multi": "Multi-agents : collecte, analyse, rapport",
          "rag": "Agent unique avec RAG"}


def _n(id_, label, x, y, desc, fichier="", fonction="", entree="", sortie=""):
    return {"id": id_, "label": label, "x": x, "y": y, "description": desc,
            "file": fichier, "function": fonction, "input": entree, "output": sortie}


def _e(a, b, label=""):
    return {"id": f"{a}-{b}", "source": a, "target": b, "label": label}


def construire(fw, var):
    f, fn = FICHIERS[(fw, var)]
    outil = _n("tool_parser", "Outil : decouper_regles", 470, 190,
               "Lit le fichier de configuration et renvoie les règles numérotées.",
               "audit_common.py", "decouper_regles(nom_fichier)", "nom du fichier", "liste JSON {ligne, texte}")
    debut = _n("start", "Début", 0, 80, "Le nom du fichier à auditer est donné à l'agent.", "", "", "config .cfg", "")
    fin = _n("end", "Rapport final", 700, 80, "Rapport texte terminé par un bloc JSON {erreurs: [...]}.",
             "", "", "", "rapport + JSON")
    if var == "single":
        noeuds = [debut, _n("agent", "Agent (LLM + ReAct)", 230, 80,
                            "Le modèle décide d'appeler l'outil, lit le résultat, puis rédige le rapport.",
                            f, fn, "question + prompt", "rapport"), outil, fin]
        liens = [_e("start", "agent"), _e("agent", "tool_parser", "appel"), _e("tool_parser", "agent", "résultat"),
                 _e("agent", "end")]
    elif var == "multi":
        noeuds = [debut,
                  _n("collecte", "Agent de collecte", 200, 80, "Appelle l'outil et recopie les règles.", f, fn,
                     "nom du fichier", "règles numérotées"),
                  _n("analyse", "Agent d'analyse", 420, 80, "Cherche les erreurs dans les règles reçues.", f, fn,
                     "règles", "liste d'erreurs"),
                  _n("rapport", "Agent de rapport", 640, 80, "Rédige le rapport et le bloc JSON.", f, fn,
                     "liste d'erreurs", "rapport + JSON"),
                  outil, {**fin, "x": 860}]
        outil["x"], outil["y"] = 200, 230
        liens = [_e("start", "collecte"), _e("collecte", "tool_parser", "appel"), _e("collecte", "analyse"),
                 _e("analyse", "rapport"), _e("rapport", "end")]
    else:
        noeuds = [debut, _n("agent", "Agent (LLM + 2 outils)", 230, 80,
                            "Trouve les erreurs puis cherche la bonne pratique correspondante.", f, fn,
                            "question + prompt", "rapport avec BP-xx"), outil,
                  _n("tool_rag", "Outil : chercher_bonne_pratique", 470, -20,
                     "Cherche les 2 fiches les plus proches dans le corpus.", "rag_llamaindex.py",
                     "chercher_bonne_pratique(question_audit)", "description de l'erreur", "2 fiches BP-xx"),
                  _n("corpus", "Corpus + index vectoriel", 720, -20,
                     "Fiches du dossier corpus/, représentées par des vecteurs (nomic-embed-text).",
                     "rag_llamaindex.py", "_get_retriever()", "texte de la question", "fiches proches"),
                  {**fin, "y": 150}]
        liens = [_e("start", "agent"), _e("agent", "tool_parser", "appel"), _e("agent", "tool_rag", "appel"),
                 _e("tool_rag", "corpus"), _e("agent", "end")]
    return {"framework": fw, "variante": var, "title": f"{fw} : {TITRES[var]}", "mecanisme": LIEN[fw],
            "file": f, "nodes": noeuds, "edges": liens}


def toutes():
    return [construire(fw, var) for fw, var in FICHIERS]
