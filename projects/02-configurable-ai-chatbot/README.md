# Configurable AI Chatbot

A simple chatbot built with Python, Streamlit, LangChain, and Google Gemini.

## Features

- Chat interface built with Streamlit.
- Configurable response temperature.
- Multiple assistant personalities.
- Conversation history using Streamlit session state.
- Google Gemini integration through LangChain.
- Option to start a new conversation.

## Technologies

- Python
- Streamlit
- LangChain
- Google Gemini
- python-dotenv

## Project Structure

```text
02-configurable-ai-chatbot/
├── app.py
├── README.md
├── requirements.txt
└── .env.example
```

## Installation

Clone the repository and open the project folder:

```bash
git clone https://github.com/bCharry15/langchain-langgraph-ai-projects.git
cd langchain-langgraph-ai-projects/projects/02-configurable-ai-chatbot
```

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/Scripts/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file inside the project folder:

```env
GOOGLE_API_KEY=your_google_api_key
```

Do not upload the `.env` file or your real API key to GitHub.

## Run the Application

```bash
python -m streamlit run app.py
```

Then open the local URL shown by Streamlit in your browser.

## Disclaimer

This project was created for educational purposes.
