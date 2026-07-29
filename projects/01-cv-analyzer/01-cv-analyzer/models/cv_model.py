from pydantic import BaseModel, Field   

class AnalisisCV(BaseModel):
    """Modelo de datos para representar el análisis completo de un CV de un candidato"""

    nombre_candidato: str = Field(description="Nombre del candidato extraido del CV")
    experiencia_años: int = Field(description="Años totales de experiencia laboral del candidato relevante al puesto")
    habilidades_claves: list[str] = Field(description="Lista de las 5-7 habilidades claves del candidatoextraidas del CV")
    educacion: str = Field(description="Nivel educativo más alto y la especialización principal del candidato extraido del CV")
    experiencia_relevante: str = Field(description="Resumen de la experiencia laboral más relevante del candidato al puesto, incluyendo logros y responsabilidades destacadas")
    fortalezas: list[str] =Field(description="Lista de las 3-5 fortalezas principales del candidato, basadas en su experiencia y habilidades")
    areas_mejora : list[str] = Field(description="Lista de las 3-5 áreas de mejora del candidato, basadas en su experiencia y habilidades")
    porcentaje_ajuste: int = Field(description="Porcentaje de ajuste del candidato al puesto(0-100) basado en la evaluación de sus habilidades, experiencia y educación", ge=0, le=100)

