# Unidad 2.3 · Consultas de despacho y cambios

La pregunta pasa por tres pasos. Primero se valida el texto. Después se identifica el tema y se conserva la pregunta original. Por último, se elige la respuesta. En la ruta de despacho usé una plantilla, el cliente de Gemini y un lector de texto.

## Resultado de la ejecución

| Pregunta | Ruta | Respuesta |
|---|---|---|
| ¿Cuánto tarda el despacho? | Despacho | El despacho demora 3 días hábiles. |
| Quiero cambiar mi pedido | Cambio | Un ejecutivo debe revisar el cambio. No se modificó el pedido. |
| Hola | Aclarar | ¿Quieres consultar un despacho o solicitar un cambio? |

Solo la primera consulta usa Gemini. Si el servicio deja de responder se informa el plazo general del ejercicio. Una configuración inválida se informa aparte para que el error quede visible.

## Qué pasa si el mensaje mezcla dos temas

En la prueba «Quiero cambiar mi pedido antes del despacho» tiene prioridad el cambio. Así evito que el programa responda solo con el plazo y deje la solicitud sin atender. El ejercicio deriva el caso, sin modificar pedidos ni contactar a un ejecutivo.

El clasificador reconoce frases concretas. Por ejemplo, «quiero otro producto» necesita una aclaración. El plazo de tres días es un dato ficticio que usé para probar el flujo.

## Cómo probarlo

Desde la raíz del proyecto, ejecuta `python cadena.py` y escribe una de las preguntas. Para comprobar las tres rutas y los errores sin llamar a Gemini ejecuta `python -m pytest test_cadena.py -v`.

[Ver el código](../cadena.py) · [Ver las pruebas](../test_cadena.py)
