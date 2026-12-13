# Unidad 2.4 · Qué puede hacer el asistente

El asistente puede consultar el estado de un pedido ficticio y los plazos del ejercicio. Para cada mensaje, Gemini propone una categoría y el programa comprueba si corresponde a una de las dos herramientas permitidas. La respuesta sale del registro o de la política consultada.

## Prueba con el cliente real

Ejecuté estas cuatro consultas en la misma sesión.

| Mensaje | Herramienta | Resultado |
|---|---|---|
| Estado del PED-1001 | consultar_pedido | Pedido PED-1001, en tránsito. |
| ¿Sigue en tránsito mi pedido? | consultar_pedido | Pedido PED-1001, en tránsito. |
| ¿Cuál es el plazo de despacho? | consultar_politica | 3 días hábiles |
| Quiero cancelar el pedido | Ninguna | Se requiere revisión humana. No se hizo ningún cambio. |

La segunda pregunta funcionó sin repetir el código porque el asistente guarda el último pedido de la sesión. Al cerrar el programa se pierde esa referencia. Si llegan dos códigos juntos, pide uno solo para evitar confundirlos.

## Límites

- El programa no puede modificar un pedido, anularlo ni devolver dinero. No existe una herramienta de escritura.
- Las solicitudes de cancelación requieren revisión humana. El aviso no crea una solicitud en un sistema externo.
- La traza guarda la categoría y la herramienta elegida. No incluye el mensaje completo ni la clave.
- Solo usé datos ficticios. Para usar pedidos reales habría que validar la identidad y los permisos antes de mostrar un estado.

## Cómo repetir la prueba

Ejecuta `python agente.py`, ingresa las preguntas en orden y escribe `salir` al terminar. Para revisar los límites sin consumir saldo, ejecuta `python -m pytest test_agente.py -v`.

[Código del asistente](../agente.py) · [Pruebas de memoria, permisos y consultas ambiguas](../test_agente.py)
