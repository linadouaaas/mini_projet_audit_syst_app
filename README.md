# AI Agents for Automated Firewall Security Auditing

## 1. Project Overview

This project focuses on the study, implementation, and comparative evaluation of three AI agent frameworks: **LangGraph, CrewAI, and LlamaIndex**.

The objective is to develop an intelligent firewall auditing application capable of analysing firewall configurations, identifying potential security vulnerabilities, and generating structured audit reports.

The project uses a locally hosted Large Language Model (LLM) through **Ollama**, allowing the different frameworks to be evaluated under the same experimental conditions.

Three main approaches are explored:

- **Single-Agent Architecture:** One autonomous agent analyses firewall configurations and uses an external tool to identify security issues.
- **Multi-Agent Architecture:** Several specialised agents collaborate to collect firewall rules, analyse potential security problems, and generate the final report.
- **RAG Integration:** Retrieval-Augmented Generation is explored to provide agents with relevant security knowledge and additional context during the auditing process.

## 2. Project Objectives

- Study and understand modern AI agent frameworks.
- Implement the same firewall auditing task using LangGraph, CrewAI, and LlamaIndex.
- Compare single-agent and multi-agent architectures.
- Explore the integration of RAG into firewall auditing.
- Evaluate the frameworks using common experimental metrics.
- Analyse execution time, tool usage, output validity, and detection accuracy.

## 3. Technologies

- Python 3.12
- LangGraph
- CrewAI
- LlamaIndex
- Ollama
- Large Language Models (LLMs)
- Retrieval-Augmented Generation (RAG)
- FastAPI
- React
- Vite
- Node.js and npm
- JSON
- Git and GitHub

## 4. Evaluation

The implementations are evaluated using a common experimental protocol to ensure a fair comparison.

The evaluation considers:

- Detection accuracy (Precision, Recall, and F1-score).
- Tool-call success.
- JSON output validity.
- Execution time.
- Exceptions and execution reliability.

## 5. Expected Outcome

The final objective is to identify the strengths, limitations, and differences between LangGraph, CrewAI, and LlamaIndex when applied to an automated firewall security auditing task.

---

# 6. Installation and Setup Guide

This section explains how to install and run the project on a new Windows computer.

Follow the steps in order.

## 6.1 Prerequisites

Before starting, make sure you have:

- Windows 10 or Windows 11.
- Python 3.12.
- Node.js and npm.
- Git.
- Ollama.
- An Internet connection for downloading dependencies and the AI model.

### Install Python 3.12

Python 3.12 is required.

Download it from:

https://www.python.org/downloads/release/python-31210/

During installation, enable **Add Python to PATH**.

Verify the installation:

```powershell
py -3.12 --version
```

### Install Node.js

Download the LTS version from:

https://nodejs.org/

Install it using the default options.

Verify the installation:

```powershell
node --version
npm --version
```

### Install Git

Download Git for Windows:

https://git-scm.com/downloads/win

Verify:

```powershell
git --version
```

### Install Ollama

Download Ollama for Windows:

https://ollama.com/download/windows

Verify:

```powershell
ollama --version
```

Ollama is required to run the language model locally.

---

# 7. Download the Project

## Step 1 — Clone the GitHub repository

Open PowerShell and execute:

```powershell
git clone YOUR_GITHUB_REPOSITORY_URL
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with the actual URL of the project repository.

Navigate to the project directory:

```powershell
cd audit-agents
```

Make sure you are in the project root directory, where `requirements.txt` and `frontend` are located.

---

# 8. Create the Python Environment

Python 3.12 should already be installed.

## Step 2 — Create the Python environment

### 2.1 Create the virtual environment

In your existing PowerShell terminal, make sure you are in the project root directory.

For example:

```plaintext
C:\Users\YourUsername\Downloads\audit-agents
```

Execute:

```powershell
py -3.12 -m venv .venv
```

**What does this command do?**

- `py -3.12`: selects Python 3.12.
- `-m venv`: creates a virtual environment.
- `.venv`: names the environment.

This creates an isolated Python environment for this project.

### 2.2 Activate it

Execute:

```powershell
.\.venv\Scripts\Activate.ps1
```

Your PowerShell prompt should now look similar to:

```plaintext
(.venv) PS C:\Users\YourUsername\Downloads\audit-agents>
```

### 2.3 Upgrade pip

```powershell
python -m pip install --upgrade pip
```

### 2.4 Install the AI frameworks

```powershell
python -m pip install -r requirements.txt
```

This installs the Python dependencies declared by the project, including the AI frameworks and their integrations.

| Package | Purpose |
|---|---|
| LangChain | Connects language models and tools |
| LangGraph | Builds agent workflows |
| CrewAI | Coordinates multiple agents |
| LlamaIndex | Builds data retrieval and RAG systems |
| LangChain-Ollama | Connects LangChain to Ollama |
| LlamaIndex-Ollama | Connects LlamaIndex to Ollama |

This installation may take several minutes.

### 2.5 Install the website backend

Once the previous installation finishes successfully:

```powershell
python -m pip install -r requirements-web.txt
```

This installs:

- **FastAPI:** receives requests from React.
- **Uvicorn:** runs the Python web server.

---

# 9. Install React Dependencies

## Step 3 — Install React dependencies

After the Python installations finish, execute:

```powershell
cd frontend
```

Then:

```powershell
npm install
```

This installs the website dependencies declared in `package.json`.

| Package | Purpose |
|---|---|
| React | Website interface |
| React Router | Navigation between pages |
| React Flow | Interactive agent diagrams |
| Recharts | Comparison charts |
| Vite | Frontend development server |

When installation finishes, return to the project root:

```powershell
cd ..
```

---

# 10. Verify the Installations

## Step 4 — Verify the installations

Run:

```powershell
python --version
```

Expected:

```plaintext
Python 3.12.x
```

Then:

```powershell
python -m pip show fastapi uvicorn langgraph crewai llama-index-core
```

Verify that the frontend dependencies exist:

```powershell
Test-Path .\frontend\node_modules
```

Expected:

```plaintext
True
```

Also verify the backend imports:

```powershell
python -c "import fastapi, uvicorn; print('FastAPI and Uvicorn OK')"
```

Expected:

```plaintext
FastAPI and Uvicorn OK
```

---

# 11. Configure Ollama and the AI Model

## Step 5 — Install and verify the AI model

Ollama must be installed and running before starting an audit.

The project uses the customized model:

```plaintext
audit-model:latest
```

The model must be created using the project's supplied model configuration (Modelfile).

First, verify the available models:

```powershell
ollama list
```

If the project provides a Modelfile and its base model is not installed, download the required base model using the instructions supplied with that Modelfile.

Then, from the directory containing the Modelfile, create the customized model:

```powershell
ollama create audit-model:latest -f Modelfile
```

Verify that it is available:

```powershell
ollama list
```

**Important:** Use the exact Modelfile and base model required by the project. Do not replace the customized model with a different model without checking compatibility.

---

# 12. Start the Application

## Step 6 — Start the Python backend

Once the verification succeeds, make sure the virtual environment is activated.

Execute from the project root:

```powershell
python -m uvicorn backend.main:app --port 8000
```

### Backend running

If the terminal displays something similar to:

```plaintext
INFO: Started server process
INFO: Waiting for application startup.
INFO: Application startup complete.
INFO: Uvicorn running on http://127.0.0.1:8000
```

The backend is running successfully.

**Important:** Keep this terminal open. Do not press `Ctrl+C`, because that stops the backend.

## Step 7 — Check the backend in your browser

Open:

http://127.0.0.1:8000/docs

You should see the FastAPI interactive documentation with the available API routes.

This confirms that the backend is accessible locally.

## Step 8 — Start the React website

Now we will start the frontend.

### 8.1 Open a second terminal in VS Code

In VS Code:

1. Go to **Terminal** in the top menu.
2. Click **New Terminal** or click the `+` icon.
3. A second PowerShell terminal will appear.

You should now have:

- **Terminal 1:** Python / FastAPI running.
- **Terminal 2:** React / Vite.

### 8.2 Navigate to the frontend

In Terminal 2, execute:

```powershell
cd PATH_TO_PROJECT\frontend
```

Replace `PATH_TO_PROJECT` with the actual location of the cloned project.

You do not need to activate `.venv` in this terminal because React uses Node.js, not Python.

### 8.3 Start React

Execute:

```powershell
npm run dev
```

You should see something similar to:

```plaintext
VITE ready

Local: http://localhost:5173/
```

Open the displayed local URL in your browser.

The React interface should now be accessible.

---

# 13. Using the Application

Once the backend and frontend are running:

1. Open the React website.
2. Select the firewall type.
3. Upload the firewall configuration file.
4. Select the AI framework (LangGraph, CrewAI, or LlamaIndex).
5. Select the desired architecture or variant.
6. Click **Run** to start the audit.
7. Wait for the analysis to finish.
8. Review the detected issues and generated audit report.

The backend processes the request and communicates with the local Ollama model.

---

# 14. Important Notes

- Ollama must be running before launching an audit.
- The FastAPI backend must remain active during use.
- The React frontend must remain active when using the local development version.
- Keep both terminal windows open while testing.
- The `.venv` environment is specific to this project.
- The model `audit-model:latest` must be available in Ollama.

To stop the backend or frontend, press `Ctrl+C` in the corresponding terminal.




---

# 16. Architecture Overview

The local development architecture is:

```text
                 USER
                   |
                   v
             REACT FRONTEND
             (Vite / Browser)
                   |
                   v
             FASTAPI BACKEND
             localhost:8000
                   |
                   v
                OLLAMA
             localhost:11434
                   |
                   v
             AI MODEL
          audit-model:latest
                   |
                   v
             AUDIT RESULTS
```

The frontend provides the user interface, FastAPI manages the application logic, and Ollama executes the AI model locally.

**End of Installation and Usage Guide.**
