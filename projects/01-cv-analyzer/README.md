# AI CV Analyzer

AI-powered application built with Python, Streamlit, LangChain, and Google Gemini to analyze PDF resumes and evaluate how well a candidate matches a job description.

## Features

- Upload resumes in PDF format.
- Extract text from the document.
- Analyze the candidate profile with Google Gemini.
- Identify experience, education, skills, strengths, and areas for improvement.
- Calculate a match score based on the job description.
- Display the results through a Streamlit interface.

## Technologies

- Python
- Streamlit
- LangChain
- Google Gemini
- Pydantic
- PyPDF

## Project Structure

```text
01-cv-analyzer/
├── app.py
├── README.md
├── requirements.txt
├── .env.example
├── models/
├── prompts/
├── services/
└── ui/
```

## Installation

Clone the repository and open the project folder:

```bash
git clone https://github.com/bCharry15/langchain-langgraph-ai-projects.git
cd langchain-langgraph-ai-projects/projects/01-cv-analyzer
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

This project was created for educational purposes. AI-generated evaluations should not be used as the only criterion in recruitment decisions.