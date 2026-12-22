import asyncio

from llama_index.core.agent.workflow import AgentWorkflow, FunctionAgent
from llama_index.llms.ollama import Ollama

from audit_common import *


async def _run(nom_fichier: str) -> str:
    llm = Ollama(model=MODEL, base_url=BASE_URL, temperature=0, context_window=NUM_CTX,
                 request_timeout=TIMEOUT, thinking=False, additional_kwargs={"seed": 42})
    collecte = FunctionAgent(name="collecte", description="Récupère les règles du fichier.",
                             system_prompt=COLLECTE + " Ensuite passe la main à l'agent analyse.",
                             tools=[decouper_regles], llm=llm, can_handoff_to=["analyse"])
    analyse = FunctionAgent(name="analyse", description="Trouve les erreurs dans les règles.",
                            system_prompt=ANALYSE + " Ensuite passe la main à l'agent rapport.",
                            tools=[], llm=llm, can_handoff_to=["rapport"])
    rapport = FunctionAgent(name="rapport", description="Rédige le rapport final.",
                            system_prompt=RAPPORT, tools=[], llm=llm)
    wf = AgentWorkflow(agents=[collecte, analyse, rapport], root_agent="collecte")
    return str(await suivre(wf.run(user_msg=question(nom_fichier), max_iterations=15)))


def run(nom_fichier: str) -> str:
    return asyncio.run(_run(nom_fichier))
