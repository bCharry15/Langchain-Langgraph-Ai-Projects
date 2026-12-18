# LangChain, LangGraph and AI Projects

A collection of Python projects exploring Google Gemini, LangChain, and LangGraph through practical applications: resume analysis, conversational assistants, document retrieval, meeting processing, technical support, and persistent memory.

Developed while following a course and extending its exercises with Gemini integrations, local persistence, and additional application features.

## Projects

| # | Project | Description | Main technologies |
| --- | --- | --- | --- |
| 01 | [AI CV Analyzer](projects/01-cv-analyzer/) | Analyzes PDF resumes and evaluates candidate profiles against a job description using structured outputs. | Streamlit, LangChain, Gemini, Pydantic, PyPDF |
| 02 | [Configurable AI Chatbot](projects/02-configurable-ai-chatbot/) | Chat interface with configurable personalities, adjustable temperature, and session-based conversation history. | Streamlit, LangChain, Gemini |
| 03 | [Legal RAG Assistant](projects/03-legal-rag-assistant/) | Retrieves information from a local legal-document vector index to generate contextual answers. | Streamlit, LangChain, Gemini, Chroma |
| 04 | [LangGraph Meeting Processor](projects/04-langgraph-meeting-processor/) | Processes meeting notes or transcribes selected media to extract participants, topics, action items, minutes, and summaries. | LangGraph, Gemini, Google Gen AI SDK, Tkinter |
| 05 | [Helpdesk System](projects/05-helpdesk-system/) | Searches a knowledge base, classifies support requests, and routes them to an automatic response or human review. | Streamlit, LangGraph, Gemini, Chroma, SQLite |
| 06 | [Multi-User Chat System](projects/06-multiuser-chat-system/) | Supports local user profiles, multiple conversations, persistent history, and semantic memory across a user's chats. | Streamlit, LangChain, LangGraph, Gemini, Chroma, SQLite |

## Implemented Concepts

- **Prompt engineering:** task-specific instructions, assistant personalities, and dynamic context.
- **Structured outputs:** Pydantic schemas and parsers for candidate evaluations and extracted memories.
- **Retrieval-Augmented Generation:** retrieve relevant documents before generating answers.
- **Query expansion:** generate alternative queries to improve document retrieval.
- **Stateful workflows:** define LangGraph nodes, transitions, and conditional routing.
- **Human-in-the-loop processing:** pause a support workflow for human input and resume from a checkpoint.
- **Persistent conversations:** store conversation state in SQLite using individual chat threads.
- **Semantic memory:** extract useful user information, store embeddings, and retrieve relevant facts in later conversations.
- **Multimodal input:** transcribe meeting media before processing its content.

## Project Highlights

### 01 · AI CV Analyzer

A Streamlit application for comparing a candidate's resume with a job description.

- Upload a resume in PDF format.
- Extract its text.
- Analyze experience, education, and skills.
- Identify strengths and areas for improvement.
- Generate a candidate-to-position match evaluation.
- Present structured results through the interface.

[View project documentation →](projects/01-cv-analyzer/README.md)

### 02 · Configurable AI Chatbot

A conversational application with configurable assistant behavior.

- Select an assistant personality.
- Adjust response temperature.
- Maintain conversation history during the Streamlit session.
- Start a new conversation.
- Generate responses through Google Gemini.

[View project documentation →](projects/02-configurable-ai-chatbot/README.md)

### 03 · Legal RAG Assistant

An educational assistant designed to answer questions using a local legal-document index.

- Retrieve relevant document fragments with Chroma.
- Expand searches using alternative queries.
- Include retrieved context in the generation prompt.
- Separate query-generation and answer-generation configuration.

The project requires a prepared local index. Dependency installation and index setup still need a dedicated guide.

### 04 · LangGraph Meeting Processor

A sequential workflow that transforms meeting content into structured information.

- Select text, audio, or video files through a desktop file picker.
- Transcribe selected media using Gemini.
- Extract participants and discussion topics.
- Identify action items and responsibilities.
- Generate formal meeting minutes.
- Produce a brief executive summary.
- Retry transcription requests after temporary quota or availability errors.

The workflow is implemented in `procesador_reuniones_langgraph.py`.

### 05 · Helpdesk System

A technical support application that combines RAG with human review.

- Index sample Markdown documentation.
- Retrieve relevant information with Chroma and multi-query retrieval.
- Classify incoming support requests.
- Generate an automatic response or escalate to a human agent.
- Resume processing after human input using SQLite checkpoints.
- Display ticket processing history and metrics.

The project includes a setup guide and mocked workflow tests.

[View project documentation →](projects/05-helpdesk-system/README.md)

### 06 · Multi-User Chat System

A conversational application that separates individual chat history from longer-term semantic memory.

- Create and select local user profiles.
- Manage multiple conversations per user.
- Restore conversation history using LangGraph checkpoints.
- Generate conversation titles.
- Extract useful information from user messages.
- Retrieve relevant memories across the same user's chats.
- View stored memories in the Streamlit interface.
- Re-embed legacy memories into a Gemini-backed collection.
- Remove a chat's LangGraph checkpoints.

#### Memory and persistence

| Data | Storage | Purpose |
| --- | --- | --- |
| Conversation messages | SQLite through LangGraph checkpoints | Restore an individual chat's state |
| Semantic memories | Persistent Chroma collections with Gemini embeddings | Retrieve relevant information across a user's conversations |
| Chat metadata | Local JSON files | Track conversation titles and metadata |

#### Conversation workflow

1. Retrieve memories relevant to the latest user message.
2. Trim messages for the context passed to the model.
3. Generate a Gemini response using conversation history and retrieved context.
4. Extract and store useful information from the user's message.

User profiles organize local data. They do not provide authentication or access control.

## Technology Stack

| Area | Technologies |
| --- | --- |
| Language | Python |
| Web interfaces | Streamlit |
| Desktop file selection | Tkinter |
| Language models | Google Gemini |
| Model integration | LangChain Google GenAI |
| Orchestration | LangChain |
| Stateful workflows | LangGraph |
| Vector storage | Chroma / ChromaDB |
| Embeddings | Google Gemini embeddings |
| Persistence | SQLite and JSON |
| Validation and parsing | Pydantic |
| PDF processing | PyPDF |
| Media transcription | Google Gen AI SDK |

Most application interfaces and prompts are in Spanish. Documentation and code naming vary by project.

## Getting Started

### Clone the repository

```bash
git clone https://github.com/bCharry15/Langchain-Langgraph-Ai-Projects.git
cd Langchain-Langgraph-Ai-Projects
```

### Choose a project

Each project runs independently. There is no repository-wide launcher or shared dependency file.

| Project | Setup documentation |
| --- | --- |
| CV Analyzer | [Installation and usage](projects/01-cv-analyzer/README.md) |
| Configurable Chatbot | [Installation and usage](projects/02-configurable-ai-chatbot/README.md) |
| Helpdesk System | [Installation, indexing, and tests](projects/05-helpdesk-system/README.md) |
| Legal RAG Assistant | Dependency manifest and document-index setup still need to be documented |
| Meeting Processor | Dependency manifest and standalone setup guide still need to be added |
| Multi-User Chat System | Dependency manifest and standalone setup guide still need to be added |

### Example: Run the Helpdesk System

Requires Python 3.11 or newer and a Google API key with access to the configured generation and embedding models.

From the repository root, using Windows CMD:

```bat
cd projects\05-helpdesk-system
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
copy .env.example .env
```

Edit `.env` and add your Google API key:

```dotenv
GOOGLE_API_KEY=your_google_api_key
```

Build the knowledge base:

```bat
.venv\Scripts\python.exe -X utf8 setup_rag.py
```

Start the application:

```bat
.venv\Scripts\python.exe -m streamlit run app.py
```

Open the local address printed by Streamlit.

Other projects may require `GOOGLE_API_KEY` to be set in the process environment. A `.env` file is used only where the application explicitly loads it.

Check each project's configuration and model names before running it.

## Tests

The Helpdesk project includes mocked tests for:

- Retrieved context.
- Automatic responses.
- Escalation and resumption after human input.

From the Helpdesk directory, after installing dependencies:

```bat
.venv\Scripts\python.exe -X utf8 -m unittest test_helpdesk_flow -v
```

These tests simulate external services without calling Gemini. They do not cover all projects in the repository.

## Current Scope

These projects document an ongoing learning process and are intended for local educational use.

- Generation, embeddings, and transcription depend on external APIs and consume provider quota.
- Local user profiles do not replace authentication.
- Conversations, metadata, and vector indexes may contain personal information.
- Generated answers and extracted information can be incomplete or incorrect.
- Resume evaluations, legal answers, meeting minutes, and support responses require human review before use.

Keep API keys, conversations, local databases, and generated indexes out of version control.

## Planned Improvements

- Add dependency manifests and setup guides for projects 03, 04, and 06.
- Expand automated tests beyond the Helpdesk workflow.
- Improve conversation-state handling and resource cleanup.
- Standardize configuration and error reporting.
- Add screenshots and usage examples for each application.

## Author

**Brayan Stiven Charry Vela**

Systems Engineering student at Universidad del Cauca.

[GitHub](https://github.com/bCharry15)
