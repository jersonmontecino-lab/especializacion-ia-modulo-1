# Unidad 2.5 · Cuántas fuentes necesita una respuesta

Preparé un [manual ficticio de soporte](../corpus) con tres temas. Cada párrafo tiene su propio identificador. El programa usa Gemini para representarlo como un vector y lo guarda en Chroma. La búsqueda compara los vectores por distancia coseno.

La primera ejecución guardó tres fragmentos. Al abrir el índice desde un segundo proceso seguían los tres y se actualizaron cero. Para evitar repetir trabajo, el programa compara una huella del texto y del modelo.

## Prueba de búsqueda

Definí de antemano qué documentos necesitaba cada pregunta. La precisión mide cuántos de los documentos recuperados sirven. La cobertura indica cuántos de los necesarios aparecieron.

| Pregunta | Fuentes esperadas | Primera coincidencia | Segunda coincidencia |
|---|---|---|---|
| Duración del envío | Despacho | Despacho | Cambios |
| Cambio después de cinco días | Cambios | Cambios | Despacho |
| Recuperar la clave | Acceso | Acceso | Cambios |
| Cambio y plazo de entrega | Cambios y despacho | Cambios | Despacho |

Con una fuente, la precisión promedio fue 100 % y la cobertura 87,5 %. Con dos, la precisión bajó a 62,5 % y la cobertura llegó a 100 %. La segunda fuente solo aportó información necesaria en la última pregunta.

## Prueba con Gemini

Pregunté «¿Qué plazo tengo para cambios y cuánto demora la entrega?».

| Fuentes | Búsqueda con vector | Generación | Total | Generación estimada en USD |
|---|---:|---:|---:|---:|
| 1 | 6,917 s | 6,914 s | 13,831 s | 0,00026800 |
| 2 | 6,071 s | 5,610 s | 11,681 s | 0,00028925 |

Con una fuente, Gemini informó los 10 días para solicitar cambios y dijo que faltaba el plazo de entrega. Con dos, también indicó los 3 días hábiles y citó ambos archivos. Para consultas de un solo tema mantendría una fuente. Para una pregunta que cruza dos condiciones usaría dos.

Hice una ejecución por configuración. Estos tiempos no permiten concluir que buscar dos fuentes sea más rápido. Los costos consideran los tokens de texto de la consulta y de la respuesta, incluido el razonamiento informado. No incluyen el costo de los vectores ni el almacenamiento. Si la API omite el consumo, el costo queda sin dato.

## Cómo repetirlo

Con el entorno activo y la clave configurada, ejecuta desde la carpeta principal los siguientes comandos.

```powershell
python -m pip install -r requirements.txt
python indice.py
python indice.py
python medir_rag.py
python -m pytest test_rag.py -q
```

La indexación inicial y las consultas usan la API. Las pruebas usan respuestas simuladas. Los tiempos y el texto pueden cambiar.

[Índice](../indice.py) · [Consulta](../servicio_rag.py) · [Medición](../medir_rag.py) · [Resultados originales](../mediciones.json)

## Medición del bloque 28

Para repetirla ejecuta `python registro_rag.py`. El [programa](../registro_rag.py) divide las reglas de los tres archivos en seis fragmentos y los guarda en un índice separado. Cada ejecución agrega cuatro filas al [registro original](../registros_latencia_costo.jsonl). Las llamadas a Gemini consumen cuota.

| Consulta | Fragmentos | Tokens de entrada | Tiempo total en segundos |
|---|---:|---:|---:|
| Envío | 3 | 85 | 11,66 |
| Cambio | 3 | 90 | 12,42 |
| Acceso | 3 | 89 | 16,10 |
| Envío | 6 | 132 | 11,59 |

En la pregunta de envío se usaron 47 tokens de entrada adicionales y se obtuvo la misma respuesta. El costo estimado de generación pasó de USD 0,00023275 a USD 0,00025950 con las tarifas del ejercicio. Se excluyen la indexación y la creación del vector. La búsqueda local tardó menos de diez milisegundos en las dos consultas de envío. El mayor tiempo se repartió entre crear el vector y generar la respuesta.

La primera consulta de acceso agotó el tiempo de espera. Se repitió y se guardó la ejecución que terminó. El registro contiene las cuatro respuestas completas, sin sumar el intento anterior.
