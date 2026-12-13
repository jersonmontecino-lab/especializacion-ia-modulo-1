# Límites de autonomía del asistente de soporte

## Herramientas y nivel de riesgo

- `consultar_pedido` tiene riesgo bajo en esta práctica. Lee el estado de un pedido ficticio. Si se usaran datos reales, habría que comprobar que el pedido pertenece a la persona que consulta.
- `consultar_politica` tiene riesgo bajo. Lee los plazos de cambio o despacho. Consultar un plazo deja intacto el pedido.

## Herramientas que requieren aprobación humana

Las dos consultas son de solo lectura y pueden ejecutarse directamente. El agente recuerda un código durante la sesión y lo descarta si recibe dos juntos. Ese dato se puede reemplazar y se pierde al cerrar el programa.

Una cancelación cambia el pedido y un reembolso mueve dinero. Ambos requieren revisión de una persona. El agente carece de herramientas para ejecutarlos. El mensaje de revisión tampoco abre un caso automáticamente.

## Revisión de trazas

Al final de cada sesión de prueba reviso la acción y la herramienta de cada turno. En las [cuatro consultas](docs/autonomia.md) hay dos lecturas del mismo pedido, una consulta de plazo y una cancelación. Las dos lecturas se explican por la pregunta de seguimiento. En la cancelación debe figurar `revision` y `ninguna`.

Hay que investigar llamadas repetidas sin una nueva pregunta, una consulta de políticas para buscar un pedido o cualquier herramienta activada durante una revisión. La traza en memoria omite los códigos y los textos. Para detectar si se mezclaron pedidos hay que comparar la conversación de prueba con el resultado.

## Qué hacer ante un comportamiento inesperado

1. Detener la sesión y dejar fuera de uso la ruta afectada.
2. Repetir el caso con datos ficticios e identificar si falló la clasificación, el código recordado o la herramienta.
3. Corregir la instrucción o la validación y agregar el caso a [las pruebas](test_agente.py).
4. Ejecutar `python -m pytest test_agente.py -q` y repetir los cuatro turnos. Reactivar la ruta solo si las consultas coinciden y la cancelación sigue sin ejecutar herramientas.
