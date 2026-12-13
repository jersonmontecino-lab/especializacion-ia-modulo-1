# Revisión de respuestas con y sin respaldo

El [ensayo](../verificar_mitigaciones.py) usa respuestas simuladas y un documento que fija el despacho en tres días hábiles. La respuesta de tres días con la cita correcta pasa. El control rechaza treinta días, el envío gratis, una fuente inexistente y un plazo sin cita.

El control tiene un límite. Si el manual menciona 3 días para despachar y 10 para cambios, una respuesta con ambos números intercambiados podría pasar. También podría no reconocer un sinónimo de «gratis». Cuando una decisión dependa de un plazo, soporte debe leer el párrafo citado y confirmar la condición antes de comprometer una fecha.

En la [prueba real](gate2.md) las dos cifras sí coincidieron con sus documentos. Esa consulta no permite generalizar a todos los casos.
