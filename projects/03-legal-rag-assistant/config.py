# Configuracion de los modelos
EMBEDDING_MODE = "models/gemini-embedding-001"
QUERY_MODEL = "models/gemini-2.5-flash"
GENERATION_MODEL = "models/gemini-2.5-flash"

# Configuracion de la ruta del vectorstore
VECTORSTORE_PATH = "C:\\Users\\Brayan\\curso_langchain\\Tema 3\\vectorstore"

# Configuracion del retriever
SEARCH_TYPE = "mmr"
MMR_DIVERSITY_LAMBDA = 0.7
MMR_FETCH_K = 20
SEARCH_K = 2