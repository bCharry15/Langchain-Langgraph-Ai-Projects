# AI CV Analyzer

Aplicación desarrollada con Python, Streamlit, LangChain y Google Gemini para analizar currículums en PDF y estimar su nivel de ajuste frente a una descripción de puesto.

## Funcionalidades

- Carga de currículums en formato PDF.
- Extracción del texto del documento.
- Evaluación estructurada con Google Gemini.
- Identificación de experiencia, educación, habilidades, fortalezas y áreas de mejora.
- Cálculo de un porcentaje de ajuste al puesto.
- Presentación de resultados mediante una interfaz de Streamlit.

## Estructura

```text
01-cv-analyzer/
├── app.py
├── models/
├── prompts/
├── services/
├── ui/
├── requirements.txt
└── .env.example
```

## Instalación

```bash
python -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
```

En PowerShell, activa el entorno con:

```powershell
.venv\Scripts\Activate.ps1
```

## Configuración

Crea un archivo `.env` a partir de `.env.example`:

```env
GOOGLE_API_KEY=your_google_ai_api_key
```

No publiques la clave de API ni currículums que contengan información personal real.

## Ejecución

```bash
streamlit run app.py
```

También puedes ejecutar:

```bash
python -m streamlit run app.py
```

## Tecnologías

- Python
- Streamlit
- LangChain
- Google Gemini
- Pydantic
- PyPDF2

## Nota

Proyecto educativo. El resultado generado por el modelo debe usarse como apoyo y no como única base para tomar decisiones de contratación.
