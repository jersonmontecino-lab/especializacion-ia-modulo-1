def definir(nombre, instruccion, ejemplo, campos):
    return {
        "nombre": nombre,
        "system_instruction": instruccion + " Responde solo con un objeto JSON según el esquema.",
        "ejemplo_usuario": ejemplo,
        "claves_esperadas": list(campos),
        "response_schema": {
            "type": "OBJECT",
            "properties": {k: {"type": v} for k, v in campos.items()},
            "required": list(campos),
        },
    }


BANCO_DE_PROMPTS = [
    definir("clasificar", "Clasifica el ticket en acceso, red u otro. Indica si requiere revisión humana en escalar.",
            "Olvidé la contraseña y no tengo acceso al correo de recuperación.",
            {"categoria": "STRING", "escalar": "BOOLEAN"}),
    definir("resumir", "Escribe en resumen solo el problema en una frase breve. En intentos devuelve un entero con la cantidad de acciones ya probadas. Si no hay acciones, usa 0.",
            "No hay conexión. Reinicié el equipo y probé otro cable.",
            {"resumen": "STRING", "intentos": "INTEGER"}),
    definir("extraer", "Extrae el código HTTP numérico y el servicio mencionado en el ticket.",
            "El portal de soporte devuelve HTTP 429.",
            {"codigo": "INTEGER", "servicio": "STRING"}),
]
