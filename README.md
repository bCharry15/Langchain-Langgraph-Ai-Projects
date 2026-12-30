<div align="center">

# LangChain, LangGraph and AI Projects

**Six Python applications that put LLMs to work: structured evaluation, RAG, stateful agent workflows, human-in-the-loop review, and persistent semantic memory.**

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-stateful_workflows-1C3C3C?style=flat-square)
![Gemini](https://img.shields.io/badge/Google_Gemini-4285F4?style=flat-square&logo=googlegemini&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Chroma](https://img.shields.io/badge/Chroma-vector_store-FF6446?style=flat-square)
![Tests](https://img.shields.io/badge/Helpdesk-mocked_tests-2EA043?style=flat-square)

</div>

---

## Overview

Each project is a self-contained application that solves a concrete problem with Google Gemini, LangChain and LangGraph. Together they cover the main building blocks of applied LLM engineering:

- **Structured outputs** validated with Pydantic instead of free text.
- **Retrieval-Augmented Generation** with Chroma, including multi-query expansion.
- **Stateful workflows** in LangGraph with conditional routing and checkpoints.
- **Human-in-the-loop**: a workflow that pauses, waits for a person, and resumes.
- **Two kinds of memory**: conversation state (SQLite checkpoints) and long-term semantic memory (embeddings).

> **Context:** these projects started from an online course and were extended with Gemini integrations, local persistence, a human-review flow, multi-user memory and additional features. They are built for local, educational use. See [Scope and limitations](#scope-and-limitations).

## Projects at a glance

| # | Project | What it does | Key techniques |
|---|---------|--------------|----------------|
| 01 | [AI CV Analyzer](projects/01-cv-analyzer/) | Compares a PDF resume with a job description and returns a structured match evaluation. | Pydantic schemas, structured output, PyPDF |
| 02 | [Configurable AI Chatbot](projects/02-configurable-ai-chatbot/) | Chat with selectable personalities and adjustable temperature. | Session state, prompt design |
| 03 | [Legal RAG Assistant](projects/03-legal-rag-assistant/) | Answers questions from a local legal-document index. | Chroma, multi-query retrieval |
| 04 | [Meeting Processor](projects/04-langgraph-meeting-processor/) | Turns meeting notes or media into participants, topics, action items, minutes and a summary. | Sequential LangGraph, multimodal transcription, retries |
| 05 | [Helpdesk System](projects/05-helpdesk-system/) | Classifies support requests, answers from a knowledge base or escalates to a human. | RAG, conditional routing, human-in-the-loop, SQLite checkpoints, tests |
| 06 | [Multi-User Chat](projects/06-multiuser-chat-system/) | Multiple profiles and chats with persistent history and cross-chat semantic memory. | LangGraph checkpoints, Chroma memories, embeddings |

<!--
Add screenshots here once captured, for example:
| CV Analyzer | Helpdesk | Multi-User Chat |
|---|---|---|
| ![cv](docs/screenshots/cv-analyzer.png) | ![helpdesk](docs/screenshots/helpdesk.png) | ![chat](docs/screenshots/multiuser-chat.png) |
-->

## Architecture of the three LangGraph workflows

### 05 · Helpdesk: RAG with human review

The graph retrieves context, classifies the request, and either answers automatically or pauses for a human. The pause is a real checkpoint: the run is stored in SQLite and resumes from where it stopped once a person responds.

```mermaid
flowchart LR
    S([Start]) --> R[Retrieve context<br/>Chroma + multi-query]
    R --> C[Classify request]
    C -->|resolvable| A[Generate final answer]
    C -->|needs a person| E[Prepare escalation]
    E --> P{{Pause: human review<br/>checkpoint in SQLite}}
    P --> H[Process human response]
    A --> Z([End])
    H --> Z
```

### 06 · Multi-user chat: two layers of memory

Conversation history and long-term memory are stored separately on purpose, so a user's facts can be recalled in a brand-new chat.

```mermaid
flowchart LR
    M[User message] --> RM[Retrieve relevant memories]
    RM --> T[Trim context]
    T --> G[Generate Gemini response]
    G --> X[Extract and store new memories]
    X --> D([Done])
    subgraph Storage
      SQ[(SQLite checkpoints<br/>per-chat messages)]
      CH[(Chroma + Gemini embeddings<br/>cross-chat memories)]
      JS[(JSON<br/>chat titles and metadata)]
    end
    G -. state .-> SQ
    RM -. read .-> CH
    X -. write .-> CH
```

| Data | Storage | Purpose |
|------|---------|---------|
| Conversation messages | SQLite via LangGraph checkpoints | Restore an individual chat |
| Semantic memories | Persistent Chroma collections with Gemini embeddings | Recall facts across a user's chats |
| Chat metadata | Local JSON files | Titles and metadata |

### 04 · Meeting processor: sequential pipeline

```mermaid
flowchart LR
    I[Text, audio or video] --> TR[Transcribe with Gemini<br/>retries on quota errors]
    TR --> P[Extract participants]
    P --> T[Identify topics]
    T --> A[Extract action items]
    A --> M[Generate formal minutes]
    M --> S[Create executive summary]
```

## Technology stack

| Area | Technologies |
|------|--------------|
| Language | Python 3.11+ |
| Models | Google Gemini (`gemini-2.5-flash` for generation, `gemini-embedding-001` for embeddings) |
| Orchestration | LangChain, LangGraph |
| Vector storage | Chroma |
| Persistence | SQLite (LangGraph checkpoints), JSON |
| Interfaces | Streamlit, Tkinter (file picker) |
| Validation and parsing | Pydantic, PyPDF2 |
| Media transcription | Google Gen AI SDK |

Prompts and interfaces are mostly in Spanish; code naming varies by project. Check each project's configuration for the exact model names before running it.

## Getting started

Each project runs independently. There is no shared launcher or repository-wide dependency file.

```bash
git clone https://github.com/bCharry15/Langchain-Langgraph-Ai-Projects.git
cd Langchain-Langgraph-Ai-Projects
```

You need Python 3.11 or newer and a [Google API key](https://aistudio.google.com/apikey) with access to the configured generation and embedding models.

| Project | Setup |
|---------|-------|
| 01 CV Analyzer | [Installation and usage](projects/01-cv-analyzer/README.md) |
| 02 Configurable Chatbot | [Installation and usage](projects/02-configurable-ai-chatbot/README.md) |
| 05 Helpdesk System | [Installation, indexing and tests](projects/05-helpdesk-system/README.md) |
| 03 Legal RAG, 04 Meeting Processor, 06 Multi-User Chat | See [dependencies for projects without a manifest](#dependencies-for-projects-without-a-manifest) |

### Quick start: Helpdesk System

**Windows (CMD):**

```bat
cd projects\05-helpdesk-system
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
copy .env.example .env
```

**macOS / Linux:**

```bash
cd projects/05-helpdesk-system
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
cp .env.example .env
```

Edit `.env` and set your key:

```dotenv
GOOGLE_API_KEY=your_google_api_key
```

Build the knowledge base, then start the app:

```bash
python -X utf8 setup_rag.py
python -m streamlit run app.py
```

(Use `.venv\Scripts\python.exe` or `.venv/bin/python` if the virtual environment is not activated.) Open the local address that Streamlit prints.

Other projects may require `GOOGLE_API_KEY` to be set in the process environment. A `.env` file is only read where the application explicitly loads it.

### Dependencies for projects without a manifest

Projects 03, 04 and 06 do not have a `requirements.txt` yet. These are the packages their code imports; install them in a virtual environment per project.

<details>
<summary><b>Show package lists</b></summary>

**03 · Legal RAG Assistant**

```
streamlit
langchain-core
langchain-classic
langchain-chroma
langchain-google-genai
```

Requires a prepared local Chroma index of your legal documents.

**04 · Meeting Processor**

```
langgraph
langchain-google-genai
google-genai
```

Tkinter ships with most Python installers; on some Linux distributions it needs a separate package.

**06 · Multi-User Chat**

```
streamlit
langgraph
langgraph-checkpoint-sqlite
langchain-core
langchain-chroma
langchain-google-genai
chromadb
pydantic
```

</details>

## Tests

The Helpdesk project includes mocked tests for retrieved context, automatic responses, and escalation with resumption after human input. They simulate external services, so they run without calling Gemini.

```bash
cd projects/05-helpdesk-system
python -X utf8 -m unittest test_helpdesk_flow -v
```

The other projects do not have automated tests yet (see the [roadmap](#roadmap)).

## Design decisions

- **Structured outputs over free text.** The CV analyzer and memory extractor use Pydantic schemas, so results can be validated and rendered reliably.
- **Separate short-term and long-term memory.** Chat state lives in LangGraph checkpoints; reusable user facts live in a vector store, so they can be recalled in a new conversation. The app can also remove a chat's checkpoints.
- **Human review is a real pause, not a flag.** The helpdesk graph is compiled with an interrupt before the human step, so the run is resumable.
- **Query expansion for retrieval.** Alternative queries are generated before searching Chroma to improve recall on short or ambiguous questions.
- **Resilient transcription.** The meeting processor retries after temporary quota or availability errors.

## Scope and limitations

These projects document an ongoing learning process and are meant for local educational use.

- Generation, embeddings and transcription depend on external APIs and consume provider quota.
- Local user profiles organize data; they are **not** authentication or access control.
- Conversations, metadata and vector indexes can contain personal information. Keep them, and your API keys, out of version control.
- Resumes, legal documents, meeting audio and support tickets are untrusted input. Model output can be incomplete, incorrect or influenced by the content it reads, so resume evaluations, legal answers, meeting minutes and support replies need human review before use.

## Roadmap

- [ ] Add `requirements.txt` and a setup guide for projects 03, 04 and 06.
- [ ] Expand automated tests beyond the Helpdesk workflow.
- [ ] Add prompt-injection test cases for the CV analyzer and the RAG projects.
- [ ] Add screenshots and usage examples for each application.
- [ ] Add a CI workflow that runs the existing tests on every push.
- [ ] Standardize configuration and error reporting across projects.
- [ ] Improve conversation-state handling and resource cleanup.

## Author

**Brayan Stiven Charry Vela**, Systems Engineering student at Universidad del Cauca, focused on secure backend development and applied AI.

[GitHub](https://github.com/bCharry15) · [LinkedIn](https://www.linkedin.com/in/brayan-steven-charry-vela-53b4b0310/)
