# Límites de la métrica de evaluación

## Qué mide

F1 combina la precisión y la cobertura de las palabras que coinciden entre la respuesta y su referencia, contando las repeticiones.

## Modos de falla conocidos

- **Mismo sentido con otras palabras.** En el caso 19, «No atendemos los sábados» y «No, el soporte no atiende el sábado» coinciden en el horario. F1 fue 0,182.
- **Explicación adicional.** En el caso 14, el modelo explicó el cierre del local. Esa información estaba en la consulta. El resultado de 0,250 penalizó una respuesta correcta.
- **Cambios de redacción.** En el caso 15 se conservan los 3000 pesos de envío, pero cambia la forma de expresar el cobro. F1 fue 0,545.
- **Coincidencia literal.** El caso 2 obtuvo 1,000. Para comprobar el resultado hubo que mirar tanto el código del pedido como su estado. La métrica por sí sola no comprueba la vigencia del dato.

## Muestra revisada

De las [20 respuestas de Gemini](../resultados_metricas.json) se revisaron las cinco con F1 más bajo y las cinco con F1 más alto. Los casos bajos fueron 19, 14, 4, 11 y 15. Los altos fueron 1, 2, 6, 12 y 18. Se comparó cada respuesta con la referencia y la condición incluida en la pregunta.

La revisión confirmó las diez como correctas y completas, sin contradicción. El [registro por caso](../revision_manual.json) contiene los tres criterios y la justificación. Los ejemplos son ficticios e independientes del manual de la aplicación.

## Recomendación de uso

Usar F1 para ordenar las respuestas que conviene revisar. Al cambiar el modelo, comparar los cinco extremos de cada grupo y verificar a mano códigos, montos, negaciones y plazos. Un valor bajo por sí solo no justifica rechazar la respuesta. Esta muestra tampoco demuestra que las otras diez sean correctas.
