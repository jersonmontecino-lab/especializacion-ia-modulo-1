# Prueba desde una instalación limpia

13 de diciembre de 2026 · Windows · Python 3.14 · Versión probada `62a62ea`

Cloné el repositorio en una carpeta nueva y creé un entorno virtual independiente. Los pasos de instalación están en el [archivo de inicio](../README.md).

1. Instalé `requirements.txt` y ejecuté `python -m pip check`. No hubo conflictos. Comprobé las importaciones de requests, google.genai y dotenv.
2. Verifiqué que Git ignora `.env` y `venv/`. El comando `git log --all --oneline -- .env` no mostró registros.
3. Probé el programa con `python src/consumir_api.py`. La clave se cargó de forma local. En el entorno de prueba usé los certificados de confianza de Windows para validar la conexión HTTPS.
4. Revisé que los enlaces relativos del archivo de inicio y de la documentación apuntaran a archivos existentes.

**Pregunta de prueba**  
Explica en una frase para qué sirve un entorno virtual de Python.

**Respuesta obtenida**  
Un entorno virtual de Python sirve para aislar las dependencias y librerías de un proyecto, evitando conflictos de versiones con otros proyectos en el mismo sistema.

El programa terminó con código 0. La respuesta puede cambiar entre consultas.

## Pruebas de salida estructurada

| Tarea | Primer ensayo | Segundo ensayo |
|---|---:|---:|
| Clasificar un caso de acceso | 3/3 | 3/3 |
| Resumir un problema de conexión | 1/3 | 3/3 |
| Extraer un error HTTP y el servicio | 3/3 | 3/3 |

En el primer ensayo, dos consultas de resumen agotaron el tiempo de espera. El segundo ensayo conservó las mismas entradas. Se precisó cómo contar las acciones que el usuario ya había probado.

[Primer registro](../prompts/registro_inicial.json) · [Segundo registro](../prompts/registro_resultados.json)
