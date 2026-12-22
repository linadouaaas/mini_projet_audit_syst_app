import os

os.environ.setdefault("CREWAI_DISABLE_TELEMETRY", "true")
os.environ.setdefault("CREWAI_TRACING_ENABLED", "false")

from crewai import LLM, Agent, Crew, Task
from crewai.tools import tool

from audit_common import *


def run(nom_fichier: str) -> str:
    llm = LLM(model=f"ollama/{MODEL}", base_url=f"{BASE_URL}/v1", temperature=0,
              seed=42, timeout=TIMEOUT, reasoning_effort="none",
              context_window_size=NUM_CTX)
    auditeur = Agent(role="Auditeur de pare-feu", goal="Trouver les erreurs de configuration",
                     backstory=SYSTEM, llm=llm, tools=[tool(decouper_regles)],
                     max_iter=5, verbose=False)
    tache = Task(description=question(nom_fichier), agent=auditeur,
                 expected_output="Un rapport terminé par le bloc JSON demandé")
    return Crew(agents=[auditeur], tasks=[tache]).kickoff().raw
