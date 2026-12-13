# Unidad 2.2 · ¿Sirve comparar solo las palabras?

Probé cinco consultas de soporte con datos ficticios. Antes de consultar a Gemini dejé escrita una respuesta de referencia para cada pregunta. Guardé las [respuestas originales](../salidas.json) para repetir la evaluación sin consumir saldo.

## Cómo hice la comparación

Pasé los textos a minúsculas, separé las palabras y conservé los números, las tildes y la palabra «no». Para cada par armé un vocabulario común y conté las apariciones de cada palabra. Si la referencia dice «no» una vez y la respuesta lo repite, cuenta un solo acierto.

La precisión indica qué parte de lo que respondió el modelo coincide con la referencia. La cobertura indica cuánto de la referencia apareció en la respuesta. F1 combina ambas medidas con la media armónica.

| Consulta | Precisión | Cobertura | F1 | Revisión |
|---|---:|---:|---:|---|
| Plazo de despacho | 0,833 | 0,833 | 0,833 | Conservó los 3 días hábiles. Cambió «tarda» por «demora». |
| Estado del pedido | 1,000 | 1,000 | 1,000 | Coincidieron el código y el estado en tránsito. |
| Cambio de producto | 0,500 | 0,700 | 0,583 | Indicó los 10 días y aclaró desde cuándo se cuentan. |
| Entrega el domingo | 0,500 | 0,500 | 0,500 | Respondió correctamente que no hay despacho. |
| Recuperación de clave | 0,600 | 0,750 | 0,667 | Mencionó el enlace correcto. |

El F1 promedio fue **0,717**. No significa que el modelo haya contestado bien el 71,7 % de las preguntas.

## Dos casos que revisé aparte

En el cuarto caso esperaba «No se realizan entregas los domingos». Recibí «No, no hay despacho los domingos». Aunque solo coincidieron tres palabras, ambas respuestas sirven para decidir si conviene esperar el pedido ese día.

Para comprobar el caso contrario, cambié a mano el plazo de 3 a 8 días en la primera referencia. La frase «El despacho tarda 8 días hábiles» obtiene 0,833, igual que la respuesta correcta de Gemini. La diferencia para el cliente es de cinco días. Este ejemplo es una prueba de control y queda fuera del promedio.

## Límites y próximo ajuste

La muestra es pequeña y cada pregunta incluye los datos necesarios. Queda por probar qué ocurre si falta información o si aparecen dos plazos distintos. Además, el conteo pierde el orden de las palabras. Para evaluar consultas de despacho revisaría por separado el código de pedido, el plazo, la unidad de tiempo y las negaciones.

## Cómo repetirlo

Desde la raíz del proyecto ejecuta `python evaluar.py` y luego `python -m pytest test_pipeline.py -q`.

- [Limpieza y métricas](../pipeline.py)
- [Evaluación de las cinco respuestas](../evaluar.py)
- [Vectores y resultados por consulta](../resultados.json)
- [Pruebas de casos límite](../test_pipeline.py)
