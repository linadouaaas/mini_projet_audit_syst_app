import asyncio

from llama_index.core.agent.workflow import FunctionAgent
from llama_index.llms.ollama import Ollama

from audit_common import *


async def _run(nom_fichier: str) -> str:
    # context_window et request_timeout explicites : les valeurs par défaut diffèrent
    llm = Ollama(model=MODEL, base_url=BASE_URL, temperature=0, context_window=NUM_CTX,
                 request_timeout=TIMEOUT, thinking=False, additional_kwargs={"seed": 42})
    agent = FunctionAgent(tools=[decouper_regles], llm=llm, system_prompt=SYSTEM)
    return str(await agent.run(question(nom_fichier), max_iterations=5))


def run(nom_fichier: str) -> str:
    return asyncio.run(_run(nom_fichier))
