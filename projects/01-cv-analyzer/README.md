\# AI CV Analyzer



AI-powered application built with Python, Streamlit, LangChain, and Google Gemini to analyze resumes in PDF format and evaluate how well a candidate matches a job description.



\## Overview



The AI CV Analyzer extracts information from a PDF resume and uses a large language model to generate a structured evaluation of the candidate.



The application helps identify:



\- Candidate profile and professional background.

\- Relevant technical and soft skills.

\- Experience related to the job description.

\- Strengths and potential gaps.

\- Overall compatibility with the position.

\- Recommendations for improving the resume.



\## Features



\- Upload resumes in PDF format.

\- Extract text from PDF documents.

\- Enter a custom job description.

\- Analyze resumes using Google Gemini.

\- Generate structured evaluation results.

\- Display the analysis through a Streamlit interface.

\- Separate business logic, prompts, services, models, and user interface components.



\## Project Structure



```text

01-cv-analyzer/

├── app.py

├── README.md

├── requirements.txt

├── .env.example

│

├── models/

│   ├── \_\_init\_\_.py

│   └── cv\_model.py

│

├── prompts/

│   ├── \_\_init\_\_.py

│   └── cv\_prompts.py

│

├── services/

│   ├── \_\_init\_\_.py

│   ├── cv\_evaluator.py

│   └── pdf\_processor.py

│

└── ui/

&#x20;   ├── \_\_init\_\_.py

&#x20;   └── streamlit\_ui.py

```



\## Technologies



\- Python

\- Streamlit

\- LangChain

\- Google Gemini

\- Pydantic

\- PyPDF

\- python-dotenv



\## Requirements



\- Python 3.10 or later.

\- A Google Gemini API key.

\- Git.



\## Installation



Clone the repository:



```bash

git clone https://github.com/bCharry15/langchain-langgraph-ai-projects.git

```



Navigate to the project directory:



```bash

cd langchain-langgraph-ai-projects/projects/01-cv-analyzer

```



Create a virtual environment:



```bash

python -m venv .venv

```



Activate the virtual environment in Git Bash on Windows:



```bash

source .venv/Scripts/activate

```



Install the required dependencies:



```bash

pip install -r requirements.txt

```



\## Environment Variables



Create a `.env` file inside the project directory.



You can use `.env.example` as a reference:



```env

GOOGLE\_API\_KEY=your\_google\_api\_key

```



Never upload your real `.env` file or API keys to GitHub.



\## Running the Application



Run the Streamlit application:



```bash

python -m streamlit run app.py

```



Streamlit will display a local URL similar to:



```text

http://localhost:8501

```



Open that URL in your browser.



\## Application Workflow



1\. The user uploads a resume in PDF format.

2\. The application extracts the text from the document.

3\. The user enters the target job description.

4\. LangChain sends the resume and job information to Google Gemini.

5\. Gemini generates a structured candidate evaluation.

6\. Streamlit displays the analysis to the user.



\## Security



This project uses environment variables to protect sensitive credentials.



The following files and directories should not be committed:



```text

.env

.venv/

venv/

\_\_pycache\_\_/

\*.pyc

```



The `.env.example` file is included only as a configuration template and does not contain real credentials.



\## Learning Objectives



This project demonstrates:



\- Integration of large language models with Python.

\- Prompt design for structured analysis.

\- PDF text extraction.

\- Structured output validation with Pydantic.

\- Modular application architecture.

\- Streamlit user interface development.

\- Secure management of API credentials.



\## Project Status



Completed as an educational project and available for future improvements.



Possible future enhancements include:



\- Support for multiple resume formats.

\- Comparison between multiple candidates.

\- Resume improvement suggestions by section.

\- Exporting evaluations to PDF.

\- Persistent analysis history.

\- Authentication and user accounts.



\## Disclaimer



This application is intended for educational and demonstration purposes.



AI-generated evaluations should not be used as the only criterion in recruitment or employment decisions.



\## Author



\*\*Brayan Charry\*\*



Systems Engineering student interested in artificial intelligence, software development, and modern AI application architectures.

