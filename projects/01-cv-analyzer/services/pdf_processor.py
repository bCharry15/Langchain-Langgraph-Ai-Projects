import PyPDF2
from io import BytesIO

def extraer_texto_pdf(archivo_pdf):
    try:
        pdf_reader = PyPDF2.PdfReader(BytesIO(archivo_pdf.read()))
        texto_completo = ""

        for numero_pagina, pagina in enumerate(pdf_reader.pages, 1):
            texto_pagina = pagina.extract_text()
            if texto_pagina.strip():  # Verificar si la página tiene texto
                texto_completo += f"\n\n--- Página {numero_pagina} ---\n\n"
                texto_completo += texto_pagina + "\n"

        texto_completo = texto_completo.strip()  # Eliminar espacios en blanco al inicio y al final

        if not texto_completo:
            return "Error: El PDF no contiene texto extraíble."

        return texto_completo
    
    except Exception as e:
        return f"Error al procesar el PDF: {str(e)}"