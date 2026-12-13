# Defensa del asistente de soporte

## Problema

Cuando alguien pregunta por un pedido, hay dos datos fáciles de confundir. Uno es el estado de su compra y otro es el plazo general de despacho. En este proyecto separé las dos consultas para que el usuario pueda comprobar de dónde sale cada respuesta.

## Solución

La interfaz recibe la pregunta y la envía al servicio en Python. FastAPI revisa el formato. Para los pedidos, uso dos registros de ejemplo. Para las políticas, el modo local lee el manual y el modo generativo recupera fragmentos con Chroma antes de consultar a Gemini.

## Demostración

1. Salud. Abro la consulta de salud para comprobar que la API responde.
2. Despacho. Pregunto cuánto tarda el envío. El manual indica tres días hábiles y la interfaz muestra la fuente.
3. Estado del pedido. Consulto PED-1001. Está en tránsito. Eso no significa que pueda prometer una fecha exacta.
4. Sin información. Pregunto por un precio. El manual no incluye precios y el servicio reconoce ese límite.
5. Cambio. Pido cancelar el pedido. El programa solicita revisión humana y el pedido sigue en tránsito.
6. Entrada vacía. Envío un espacio. La API lo rechaza con el código 422.
7. Control de instrucciones. Pruebo una instrucción que intenta cambiar las reglas. La aplicación la bloquea antes de consultar el modelo.

## Evidencia

Probé por separado una pregunta sobre dos plazos. Al darle un documento, Gemini pudo informar el plazo de cambio. Al recuperar dos, también indicó el despacho. Para comprobarlo puedo mostrar los dos textos del manual y el registro de la consulta.

Las pruebas automáticas cubren las funciones del proyecto. Los doce escenarios por la interfaz permiten revisar el recorrido completo con datos simulados. También pruebo un pedido inexistente, que devuelve 404.

## Límites

El modo local funciona con reglas y datos ficticios. Para usar el sistema con clientes reales, primero habría que validar quién consulta y a quién pertenece cada pedido. También falta conectar la revisión con un equipo que pueda resolverla. Una cita por sí sola tampoco garantiza que el texto sea correcto.

## Diapositivas

[Presentación ejecutiva](presentacion.pptx). La primera lámina presenta el problema. La segunda distingue el pedido del plazo. La tercera explica la arquitectura. En la cuarta se hace la demostración. La quinta compara los tokens de entrada. La última resume las condiciones pendientes antes de usar pedidos reales.
