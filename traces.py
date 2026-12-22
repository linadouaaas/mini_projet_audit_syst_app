"""Affiche les étapes de l'agent mono-agent d'un framework (critère « traces »).
Usage : python traces.py langgraph|crewai|llamaindex [config_A.xml] [--dataset cisco]"""
import asyncio
import sys

from audit_common import *

fw = sys.argv[1]
cfg = sys.argv[2] if len(sys.argv) > 2 else "config_A.xml"

if fw == "langgraph":
    from langchain.agents import create_agent
    from langchain_ollama import ChatOllama
    llm = ChatOllama(model=MODEL, base_url=BASE_URL, temperature=0, seed=42, num_ctx=NUM_CTX,
                     reasoning=False, client_kwargs={"timeout": TIMEOUT})
    agent = create_agent(llm, tools=[decouper_regles], system_prompt=SYSTEM)
    for etape in agent.stream({"messages": [("user", question(cfg))]}, stream_mode="updates"):
        for noeud, maj in etape.items():
            for m in maj["messages"]:
                print(f"[{noeud}] {type(m).__name__}: {str(m.content)[:120]!r} {getattr(m, 'tool_calls', '')}")

elif fw == "crewai":
    import os
    os.environ.setdefault("CREWAI_DISABLE_TELEMETRY", "true")
    from crewai import LLM, Agent, Crew, Task
    from crewai.tools import tool
    llm = LLM(model=f"ollama/{MODEL}", base_url=f"{BASE_URL}/v1", temperature=0, seed=42,
              timeout=TIMEOUT, reasoning_effort="none", context_window_size=NUM_CTX)
    a = Agent(role="Auditeur de pare-feu", goal="Trouver les erreurs", backstory=SYSTEM, llm=llm,
              tools=[tool(decouper_regles)], verbose=True)
    t = Task(description=question(cfg), agent=a, expected_output="Un rapport avec le JSON")
    Crew(agents=[a], tasks=[t], verbose=True).kickoff()

elif fw == "llamaindex":
    from llama_index.core.agent.workflow import FunctionAgent
    from llama_index.llms.ollama import Ollama

    async def main():
        llm = Ollama(model=MODEL, base_url=BASE_URL, temperature=0, context_window=NUM_CTX,
                     request_timeout=TIMEOUT, thinking=False, additional_kwargs={"seed": 42})
        agent = FunctionAgent(tools=[decouper_regles], llm=llm, system_prompt=SYSTEM)
        handler = agent.run(question(cfg), max_iterations=5)
        async for ev in handler.stream_events():
            print(type(ev).__name__, str(getattr(ev, "tool_name", "")), str(getattr(ev, "tool_output", ""))[:80])
        await handler
    asyncio.run(main())
