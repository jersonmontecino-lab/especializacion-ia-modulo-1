# Unidad 2.6 · Cómo mantener al día las respuestas de soporte

Elegí consultar el manual mediante RAG. En la [prueba anterior](recuperacion.md), la pregunta que combinaba cambios y despacho quedó incompleta cuando el asistente recibió un solo documento. Al incluir el segundo pudo indicar ambos plazos y citar su origen. Para ese problema, entrenar el modelo no era el primer ajuste que necesitaba.

## Comparación para este caso

Usé una escala de 1 a 5, donde 5 indica mayor conveniencia. Los puntajes son una valoración del proyecto. Los pesos dan prioridad a mantener los plazos al día y a comprobar la fuente.

| Criterio | Peso | RAG | Ajuste completo | PEFT con adaptadores | Instrucciones entrenables |
|---|---:|---:|---:|---:|---:|
| Actualizar una política sin entrenar | 35 % | 5 | 1 | 2 | 2 |
| Citar el documento vigente | 30 % | 5 | 1 | 1 | 1 |
| Trabajar con pocos datos etiquetados | 20 % | 5 | 1 | 3 | 3 |
| Mantener un formato uniforme | 15 % | 3 | 5 | 4 | 3 |
| **Promedio ponderado** | **100 %** | **4,70** | **1,60** | **2,20** | **2,05** |

El ajuste completo modifica los pesos del modelo. PEFT permite entrenar una parte pequeña, por ejemplo adaptadores o instrucciones continuas. Comparé estas dos variantes por separado. Ambas requieren un modelo compatible y datos de evaluación. La consulta al manual funciona con el cliente actual y permite cambiar un párrafo sin recalcular todo el índice.

## Preparación del laboratorio

Con `python personalizacion.py` preparé [diez ejemplos simulados](../ejemplos.jsonl), dos por cada categoría. Revisé que las preguntas fueran únicas, que los mensajes estuvieran en orden y que cada respuesta fuera un JSON con una categoría válida.

Si etiquetar y revisar un ejemplo tomara tres minutos, preparar 100 requeriría cinco horas. Es una estimación de trabajo. No entrené un modelo ni medí el gasto de entrenamiento. Diez ejemplos permiten revisar el formato, pero no bastan para demostrar que el modelo generaliza.

## Cuándo revisaría esta decisión

Si los documentos recuperados son correctos y el asistente sigue confundiendo una consulta con una solicitud de cambio, guardaría ejemplos ficticios de ambos casos. Separaría preguntas para evaluación y compararía la clasificación actual con una alternativa ajustada. Mantendría el manual como fuente de plazos.
