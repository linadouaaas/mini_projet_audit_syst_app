from langchain.agents import create_agent
from langchain_ollama import ChatOllama

from audit_common import *


def run(nom_fichier: str) -> str:
    llm = ChatOllama(model=MODEL, base_url=BASE_URL, temperature=0, seed=42,
                     num_ctx=NUM_CTX, reasoning=False,
                     client_kwargs={"timeout": TIMEOUT})
    agent = create_agent(llm, tools=[decouper_regles], system_prompt=SYSTEM)
    res = agent.invoke({"messages": [("user", question(nom_fichier))]},
                       config={"recursion_limit": 10})
    return res["messages"][-1].text
