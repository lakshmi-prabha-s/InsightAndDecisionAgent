# AI Leadership Insight & Decision Agent

An Agentic RAG (Retrieval-Augmented Generation) system built to serve as an AI-powered assistant for organizational leadership. This system ingests internal company documents, dynamically retrieves relevant context, and utilizes tool-calling to answer strategic queries and generate visual trend reports.

## Architecture Overview

Standard RAG architectures often struggle with complex, multi-step organizational queries. This project implements an **Agentic RAG** approach using **LangGraph** and a large language model reasoning engine (ReAct pattern). 



Instead of a linear `Retrieve -> Generate` pipeline, the agent acts autonomously to:
1. **Analyze** the leadership query.
2. **Decide** if it needs to search the internal knowledge base or generate a visualization.
3. **Execute** the appropriate tool(s).
4. **Synthesize** a final, grounded executive report.

### Key Components
* **Orchestration:** LangGraph (State Machine / ReAct Agent)
* **LLM:** Google Gemini (`gemini-2.5-flash` for high-speed reasoning and tool calling)
* **Embeddings:** Google Gemini (`models/gemini-embedding-001`)
* **Vector Store:** ChromaDB (Local, serverless for easy testing)
* **Tools:** * `search_company_documents`: Semantic search over chunked internal reports.
  * `generate_trend_plot`: A sandboxed matplotlib tool that accepts data arrays to securely generate and save PNG charts to disk.

---

## Repository Structure

```text
leadership-insight-agent/
│
├── data/                      # Place your internal .txt / .md documents here
├── output_plots/              # Generated visual trend graphs are saved here
├── src/
│   ├── config.py              # Environment variables and model configurations
│   ├── ingest.py              # Document ingestion, chunking, and embedding logic
│   ├── tools.py               # Tool definitions (Retriever, Plotter)
│   ├── agent.py               # LangGraph ReAct agent definition
│   └── main.py                # Interactive CLI entry point
│
├── .env                       # Environment variables (API Keys)
├── requirements.txt           # Python dependencies (version-pinned)
└── README.md                  # System documentation

```

---

## Setup Instructions

### 1. Prerequisites

* Python 3.10+
* An active Google Gemini API Key

### 2. Installation

Clone the repository and set up a virtual environment to keep dependencies isolated:

```bash
git clone <your-repo-url>
cd leadership-insight-agent
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`

# Install dependencies (ensure LangGraph and LangChain are version-pinned)
pip install -r requirements.txt

```

### 3. Configuration

Create a `.env` file in the root directory and add your API key. You can use the provided `.env.example` as a template.

```text
# .env
GOOGLE_API_KEY=your_gemini_api_key_here
```


---

## Usage Guide

### Step 1: Ingest Documents

Before querying the agent, you must process the documents and build the vector database. By default, if the `data/` folder is empty, the script will generate a set of mock quarterly reports to ensure immediate testability.

```bash
python -m src.ingest
```

*Expected Output: "Creating vector store with X chunks... Ingestion complete."*

### Step 2: Run the Agent

Launch the interactive command-line interface to start asking questions.

```bash
python -m src.main
```

### Example Queries to Try

1. **Standard Retrieval:** *"What were the key risks highlighted in the last quarter?"*
2. **Synthesis & Identification:** *"Which departments are underperforming right now based on the reports?"*
3. **Tool Chaining (Retrieval + Plotting):** *"What is our current revenue trend across Q1 and Q2? Please plot this for me."*

---

## Assumptions & Production Path

To fulfill the requirements while keeping the submission easy to test locally, the following assumptions were made:

* **Local Execution:** ChromaDB is used in persistent local mode to avoid requiring Docker or cloud infrastructure for the reviewer.
* **Safe Execution:** To generate graphs, the LLM passes structured JSON to a dedicated plotting tool rather than executing arbitrary Python code (REPL), ensuring security.
* **API Stability:** Frameworks like LangGraph update frequently. To ensure reliable execution for reviewers, the dependencies in `requirements.txt` should be strictly pinned (e.g., via `pip freeze`).

### Future Work for Production (AI SDLC)

Transitioning this prototype to a production environment requires rigorous engineering practices. My roadmap for scaling this system includes:

1. **Agentic Evaluation Frameworks:** Before deploying model updates or prompt changes, I would implement robust evaluation pipelines (e.g., LLM-as-a-judge) to systematically measure retrieval recall, tool-calling accuracy, and hallucination rates.
2. **Automated Workflows for Schema Changes:** As document metadata evolves (e.g., adding Role-Based Access Control tags or temporal decay weightings), the system needs automated CI/CD workflows to handle zero-downtime vector database schema migrations.
3. **Mature AI SDLC Integration:** Incorporating tracing and observability tools (like LangSmith) to monitor LangGraph execution steps, track token usage, and debug complex multi-turn reasoning loops in real-time.

## Evolution: Towards Autonomous Research & Decision-Making

The current Agentic RAG implementation serves as the foundational reasoning engine. To fulfill the vision of an autonomous system capable of handling open-ended, complex strategic questions, the architecture must evolve from a single ReAct loop into a **Multi-Agent Deep Research System**.



The evolutionary roadmap to achieve true autonomy includes:

1. **Plan-and-Execute Architecture:** Instead of immediately attempting to answer an open-ended question (e.g., *"Should we expand our supply chain into South America?"*), a "Planner Agent" will first break the broad query down into a step-by-step research plan.
2. **Multi-Agent Collaboration:** The system will delegate those sub-tasks to specialized sub-agents. 
   * *Internal Analyst Agent:* Queries the vector DB for historical company data.
   * *Web Research Agent:* Uses web-search APIs to gather current market trends and competitor analysis.
   * *Synthesizer Agent:* Compiles the independent findings into a cohesive strategic briefing.
3. **Iterative Deep Research:** Implementing a "Critique & Revise" loop. The system will autonomously evaluate its own findings, identify gaps in its knowledge, generate follow-up queries, and continue researching until the strategic question is thoroughly resolved.
4. **Human-in-the-Loop (HITL) for Safe Decision-Making:** Before the AI takes consequential actions based on its research, LangGraph's state checkpointing will be used to pause execution, requiring human leadership to approve the final decision, ensuring safe AI governance.