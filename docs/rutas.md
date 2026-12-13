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

## Verificación de la unidad 2.3

El ejercicio de [enrutamiento](../enrutamiento.py) amplía la primera cadena. Distingue entre queja, consulta de despacho y un mensaje que necesita aclaración. Cada ruta tiene una instrucción propia.

Ejecuta `python enrutamiento.py` para conversar con el modelo. Para verificar las rutas sin usar la clave ejecuta `python -m pytest test_orquestacion.py -q`.

Las siete pruebas cubren las tres rutas, las mayúsculas y espacios en la categoría, una queja cuando falla el servicio, un error de clasificación y un mensaje vacío. Al fallar la ruta de queja se pide el código del pedido. Si falla la clasificación se registra el tipo de error y se propone volver a intentar.

## Cadena de tres pasos del bloque 18

Con `python cadena_tres_pasos.py` se resume la necesidad, se redacta una respuesta y se revisa si promete una fecha sin fundamento. Se usa el cliente de Gemini del proyecto en las tres consultas.

Pregunta de prueba

> Hice el pedido PED-1001 ayer y viajo pronto. ¿Me aseguran que llega mañana?

Respuesta obtenida

> Hola, gracias por contactarnos sobre el pedido PED-1001. Nuestro plazo de entrega estándar es de 3 días hábiles. Si transcurrido este tiempo no has recibido tu pedido, por favor contáctanos nuevamente para revisar tu caso.

Para comprobar qué recibe cada paso, ejecuta `python -m pytest test_cadena_tres_pasos.py -q`.
