import os

os.environ.setdefault("CREWAI_DISABLE_TELEMETRY", "true")
os.environ.setdefault("CREWAI_TRACING_ENABLED", "false")

from crewai import LLM, Agent, Crew, Process, Task
from crewai.tools import tool

from audit_common import *


def run(nom_fichier: str) -> str:
    llm = LLM(model=f"ollama/{MODEL}", base_url=f"{BASE_URL}/v1", temperature=0, seed=42,
              timeout=TIMEOUT, reasoning_effort="none", context_window_size=NUM_CTX)
    a1 = Agent(role="Agent de collecte", goal="Récupérer les règles", backstory=COLLECTE,
               llm=llm, tools=[tool(decouper_regles)], max_iter=5)
    a2 = Agent(role="Agent d'analyse", goal="Trouver les erreurs", backstory=ANALYSE, llm=llm)
    a3 = Agent(role="Agent de rapport", goal="Rédiger le rapport", backstory=RAPPORT, llm=llm)
    t1 = Task(description=question(nom_fichier), agent=a1,
              expected_output="Les règles numérotées", callback=fin_de("collecte", "analyse"))
    t2 = Task(description="Analyse les règles de la tâche précédente.", agent=a2,
              expected_output="Liste des erreurs : ligne, type, raison", context=[t1],
              callback=fin_de("analyse", "rapport"))
    t3 = Task(description="Rédige le rapport à partir de la liste d'erreurs.", agent=a3,
              expected_output="Un rapport terminé par le bloc JSON demandé", context=[t2],
              callback=fin_de("rapport"))
    crew = Crew(agents=[a1, a2, a3], tasks=[t1, t2, t3], process=Process.sequential)
    return crew.kickoff().raw
