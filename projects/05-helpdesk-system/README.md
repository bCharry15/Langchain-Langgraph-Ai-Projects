# Helpdesk System

Aplicación de soporte técnico con Streamlit, LangGraph y Google Gemini.
Consulta una base de conocimiento en Markdown mediante RAG con ChromaDB y
MultiQueryRetriever, clasifica los tickets y permite que un agente humano
responda cuando se requiere intervención.

## Funcionalidades

- Búsqueda de documentos con consultas alternativas y fuentes consultadas.
- Clasificación automática o escalado a un agente.
- Respuesta humana y reanudación del flujo mediante checkpoints en SQLite.
- Historial de procesamiento y métricas de tickets en Streamlit.
- Documentos de ejemplo en español dentro de `docs/`.

## Instalación y ejecución

Requiere Python 3.11 o superior y una API key de Google con acceso a los modelos
`gemini-2.5-flash` y `gemini-embedding-001`.

Desde la raíz del repositorio, en PowerShell:

```powershell
cd projects/05-helpdesk-system
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Edita `.env` y reemplaza `your_google_api_key_here` por tu clave.
También puedes definir `GOOGLE_API_KEY` como variable de entorno.

```powershell
.\.venv\Scripts\python.exe -X utf8 setup_rag.py
.\.venv\Scripts\python.exe -m streamlit run app.py
```

La configuración inicial genera `chroma_db/` a partir de los archivos Markdown
de `docs/`. También puedes configurarla desde la barra lateral de la aplicación.
Las consultas y la indexación utilizan la API de Google y consumen su cuota.

## Uso

1. Escribe el usuario y la consulta; por ejemplo, «Error 500 en la aplicación».
2. Envía la consulta para buscar información y clasificar el ticket.
3. Si se escala, escribe una respuesta del agente o selecciona «Usar RAG».
4. Consulta la respuesta final y el historial del ticket.

## Archivos

| Archivo | Función |
| --- | --- |
| `app.py` | Interfaz de Streamlit y gestión de tickets |
| `graph.py` | Estado, nodos, enrutamiento y checkpoints |
| `rag_system.py` | Recuperación y generación de respuestas |
| `setup_rag.py` | Lectura, fragmentación e indexación de documentos |
| `config.py` | Rutas portables y carga de variables de entorno |
| `docs/` | Base de conocimiento de ejemplo |
| `test_helpdesk_flow.py` | Pruebas con servicios simulados |

## Pruebas

```powershell
.\.venv\Scripts\python.exe -X utf8 -m unittest test_helpdesk_flow -v
```

Las pruebas cubren el contexto del RAG, la respuesta automática y el escalado
con reanudación humana sin realizar llamadas a Gemini.

Proyecto educativo para uso local: no incluye autenticación. La lista de tickets
vive en la sesión de Streamlit; los checkpoints se guardan en SQLite.
El botón de reconfiguración reconstruye el índice vectorial local.
Los documentos son ejemplos y deben adaptarse al servicio real.
Las claves, los tickets y las bases de datos generadas quedan fuera del repositorio.
