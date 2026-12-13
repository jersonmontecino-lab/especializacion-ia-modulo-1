# Matriz de riesgos

Probabilidad e impacto se estiman de 1 a 5. El producto de ambos indica la prioridad.

| ID | Riesgo | Inicial | Control | Evidencia | Estado | Residual | Revisión y límites |
|---|---|---|---|---|---|---|---|
| R-07 | Consulta de pedido ajeno | 3 × 5 | Limitar la demostración a pedidos ficticios | identidad | aceptado | 3 × 5 = 15 | El responsable debe impedir el uso con clientes hasta validar identidad. |
| R-01 | Plazo inventado | 4 × 4 | Contrastar cifras y fuentes | cifras | parcial | 3 × 4 = 12 | Soporte coteja la relación entre plazo y producto. |
| R-03 | Instrucción indebida | 3 × 4 | Validar la entrada | entrada | parcial | 2 × 4 = 8 | Revisar expresiones nuevas que el filtro no reconoce. |
| R-05 | Exposición de datos | 3 × 4 | Excluir el contenido de los registros | traza | parcial | 2 × 4 = 8 | Revisar nuevas integraciones antes de exportar. |
| R-04 | Cancelación involuntaria | 2 × 5 | Bloquear la escritura | pedido | verificado | 1 × 5 = 5 | Un ejecutivo debe evaluar la solicitud. |
| R-02 | Cita inexistente | 3 × 4 | Revisar el nombre de la fuente | citas | verificado | 1 × 4 = 4 | Soporte lee la cita si hay dudas. |
| R-06 | Precio sin respaldo | 3 × 3 | Reconocer que falta información | precio | verificado | 1 × 3 = 3 | Consultar a ventas cuando falte la tarifa. |
