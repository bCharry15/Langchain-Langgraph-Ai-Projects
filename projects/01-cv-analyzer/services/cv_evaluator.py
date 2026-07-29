from langchain_google_genai import ChatGoogleGenerativeAI
from models.cv_model import AnalisisCV
from prompts.cv_prompts import crear_sistema_prompts

def crear_evaluador_cv():
    modelo_base = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.3)

    modelo_estructurado = modelo_base.with_structured_output(AnalisisCV)
    chat_prompt = crear_sistema_prompts()
    cadena_evaluacion = chat_prompt | modelo_estructurado

    return cadena_evaluacion

def evaluar_candidato(texto_cv: str, descripcion_puesto: str) -> AnalisisCV:
    try:
        cadena_evaluacion = crear_evaluador_cv()
        resultado = cadena_evaluacion.invoke({
    "texto_cv": texto_cv,
    "descripcion_puesto": descripcion_puesto
})

        return resultado

    except Exception as e:
        return AnalisisCV(
            nombre_candidato="Error al procesar el CV",
            experiencia_años=0,
            habilidades_claves=["Error al procesar el CV"],
            educacion="No se puede determinar",
            experiencia_relevante="Error durante el análisis del CV",
            fortalezas=["Requiere revisión manual del CV"],
            areas_mejora=["Verificar el CV y la descripción del puesto"],
            porcentaje_ajuste=0
        )