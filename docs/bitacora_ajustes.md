# Ajustes de las consultas de soporte

| Situación | Ajuste | Cómo se comprobó | Decisión |
|---|---|---|---|
| La consulta doble quedaba incompleta con un documento | Recuperar dos fuentes | En la [comparación](recuperacion.md) aparecieron los plazos de cambio y envío | Conservar dos para preguntas dobles |
| El usuario puede omitir la tilde de envío | Normalizar el texto en el modo local | Los casos 1 y 2 entregaron los mismos 3 días hábiles | Mantener la normalización |
| Una solicitud de cancelación incluye el mismo código que una consulta de estado | Revisar primero la intención de cancelar | El caso 4 devolvió el estado y el 5 pidió revisión humana | Mantener la prioridad de revisión |

La primera fila corresponde a Gemini. Las otras dos se comprobaron con la interfaz local. Los [escenarios](../escenarios.py) se repiten con `python registrar_ejecucion.py`.
