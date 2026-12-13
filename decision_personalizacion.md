# Decisión de personalización

## 1. El problema

El asistente debe responder preguntas de soporte y señalar de qué documento obtuvo cada plazo. Si alguien pide a la vez un cambio y el tiempo de entrega, hacen falta dos fuentes. Con una sola [faltó parte de la respuesta](docs/recuperacion.md).

## 2. Resultado del método de decisión

- RAG obtuvo 2 puntos.
- Ajuste completo obtuvo 0 puntos.
- PEFT obtuvo 1 punto.

La pauta del bloque 30 se aplicó con estos cinco criterios.

- No hay tres meses de historial que acrediten cambios mensuales del manual. Dejé ese criterio en falso de forma provisional.
- En [20 respuestas](resultados_metricas.json), 0 incumplieron el formato breve de una línea, con contenido y hasta 25 palabras. El umbral es 3. Esta comprobación no evalúa si los datos son correctos.
- Hay 10 ejemplos simulados, por debajo de los 200 etiquetados de la pauta.
- La corrección debe poder probarse el mismo día. Eso suma dos puntos a RAG y uno a PEFT.
- Se necesita una sola versión en español para soporte.

## 3. Técnica elegida y por qué

Elegí RAG. Permite corregir un párrafo del manual, actualizar su índice y repetir la consulta. Un ajuste de pesos o adaptadores exigiría preparar ejemplos, entrenar y mantener nuevas versiones cada vez que cambie el comportamiento esperado. La [comparación complementaria](docs/personalizacion.md) pondera la facilidad de actualizar y citar las fuentes por separado.

## 4. Qué necesitaría para ejecutarla

La prueba usa tres documentos, Chroma y Gemini. Para operar con clientes reales harían falta políticas vigentes, responsables de actualizarlas y un conjunto de preguntas que cubra excepciones. Hay que considerar la preparación del manual, el costo de generar vectores y respuestas y el mantenimiento del índice. Para estudiar entrenamiento faltan como mínimo 190 ejemplos adicionales y validar las etiquetas existentes.
