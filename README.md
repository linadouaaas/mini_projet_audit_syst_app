# AI Agents for Automated Firewall Security Auditing

## Project Overview

This project focuses on the study, implementation, and comparative evaluation of three AI agent frameworks: **LangGraph, CrewAI, and LlamaIndex**.

The objective is to develop an intelligent firewall auditing application capable of analysing firewall configurations, identifying potential security vulnerabilities and generating structured audit reports.

The project uses a locally hosted Large Language Model (LLM) through **Ollama**, allowing the different frameworks to be evaluated under the same experimental conditions.

Three main approaches are explored:

- **Single-Agent Architecture:** One autonomous agent analyses firewall configurations and uses an external tool to identify security issues.
- **Multi-Agent Architecture:** Several specialised agents collaborate to collect firewall rules, analyse potential security problems, and generate the final report.
- **RAG Integration:** Retrieval-Augmented Generation is explored to provide agents with relevant security knowledge and additional context during the auditing process.

## Project Objectives

- Study and understand modern AI agent frameworks.
- Implement the same firewall auditing task using LangGraph, CrewAI, and LlamaIndex.
- Compare single-agent and multi-agent architectures.
- Explore the integration of RAG into firewall auditing.
- Evaluate the frameworks using common experimental metrics.
- Analyse execution time, tool usage, output validity, and detection accuracy.

## Technologies

- Python
- LangGraph
- CrewAI
- LlamaIndex
- Ollama
- Large Language Models (LLMs)
- Retrieval-Augmented Generation (RAG)
- JSON
- Git and GitHub

## Evaluation

The implementations are evaluated using a common experimental protocol to ensure a fair comparison.

The evaluation considers:
- Detection accuracy (Precision, Recall, and F1-score).
- Tool-call success.
- JSON output validity.
- Execution time.
- Exceptions and execution reliability.

## Expected Outcome

The final objective is to identify the strengths, limitations, and differences between LangGraph, CrewAI, and LlamaIndex when applied to an automated firewall security auditing task.
