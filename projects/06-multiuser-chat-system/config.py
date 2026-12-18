import os

# Configuracion de los directorios de la aplicacion
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
USERS_DIR = os.path.join(BASE_DIR, "users") 

# Crear directorios si no existen
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(USERS_DIR, exist_ok=True)   

# Configuracion del modelo
DEFAULT_MODEL = "gemini-2.5-flash"
DEFAULT_EMBEDDING_MODEL = "gemini-embedding-001"
DEFAULT_TEMPERATURE = 0.3

# Configuracion de la memoria
MAX_VECTOR_RESULTS = 3  # Numero maximo de resultados a recuperar de la memoria vectorial
MEMORY_CATEGORIES = [
    "informacion_personal",
    "informacion_profesional"
    "preferencias_usuario",
    "historial_conversaciones",
    "informacion_relevante"
]

# Configuracion de la interfaz
PAGE_TITLE = "Chat Multi-Usuario con memoria Avanzada"
PAGE_ICON = "👨‍💻"