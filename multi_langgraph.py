from typing import TypedDict

from langchain.agents import create_agent
from langchain_ollama import ChatOllama
from langgraph.graph import END, START, StateGraph

from audit_common import *


class Etat(TypedDict):
    fichier: str
    regles: str
    erreurs: str
    rapport: str


def run(nom_fichier: str) -> str:
    llm = ChatOllama(model=MODEL, base_url=BASE_URL, temperature=0, seed=42,
                     num_ctx=NUM_CTX, reasoning=False, client_kwargs={"timeout": TIMEOUT})
    collecte = create_agent(llm, tools=[decouper_regles], system_prompt=COLLECTE)

    def n_collecte(e: Etat):
        r = collecte.invoke({"messages": [("user", question(e["fichier"]))]},
                            config={"recursion_limit": 10})
        return {"regles": r["messages"][-1].text}

    def n_analyse(e: Etat):
        return {"erreurs": llm.invoke([("system", ANALYSE), ("user", e["regles"])]).text}

    def n_rapport(e: Etat):
        return {"rapport": llm.invoke([("system", RAPPORT), ("user", e["erreurs"])]).text}

    g = StateGraph(Etat)
    g.add_node("collecte", suivi("collecte", n_collecte))
    g.add_node("analyse", suivi("analyse", n_analyse))
    g.add_node("rapport", suivi("rapport", n_rapport))
    g.add_edge(START, "collecte")
    g.add_edge("collecte", "analyse")
    g.add_edge("analyse", "rapport")
    g.add_edge("rapport", END)
    return g.compile().invoke({"fichier": nom_fichier})["rapport"]
