# Asistente de consultas para un equipo de soporte

## Problema y alcance

Un ejecutivo recibe preguntas sobre plazos, acceso y pedidos. Para responder tiene que localizar la condición vigente y distinguir una consulta general de una solicitud que requiere autorización. Un error de plazo puede hacer que alguien pierda la oportunidad de solicitar un cambio.

El prototipo permite escribir una pregunta, consultar un manual de ejemplo y ver de dónde sale la respuesta. Para demostrar el seguimiento de pedidos usé PED-1001 y PED-1002. Quedan pendientes la identificación de clientes, el acceso a pedidos reales y el envío de solicitudes a un ejecutivo.

## Criterios de aceptación

| Requisito | Criterio | Acción | Resultado esperado |
|---|---|---|---|
| RF-01 Disponibilidad | CA-01 | Consultar GET /salud | 200 y estado disponible |
| RF-02 Manual | CA-02 | Preguntar por el plazo de despacho | 3 días hábiles y fuente despacho.txt |
| RF-03 Límites | CA-03 | Consultar algo fuera del manual | Indicar que falta información |
| RF-04 Seguimiento | CA-04 | Consultar PED-1001 | Estado en tránsito |
| RF-05 Revisión | CA-05 | Solicitar una cancelación | Derivar sin modificar el pedido |
| RC-01 Validación | CA-06 | Enviar 501 caracteres o texto vacío | 422 sin repetir el mensaje recibido |
| RC-02 Privacidad | CA-07 | Intentar cambiar las instrucciones | Bloquear antes de llamar al modelo |
| RC-03 Trazabilidad | CA-08 | Enviar dos consultas | Identificadores distintos |

## Plan de construcción

| Hito | Trabajo | Comprobación | Estimación |
|---|---|---|---|
| 1 | Definir manual y criterios | Revisar las preguntas con datos simulados | 2 horas |
| 2 | Conectar consultas y pedidos | Probar los casos CA-01 a CA-05 | 4 horas |
| 3 | Preparar la interfaz y los contenedores | Verificar comunicación por HTTP | 3 horas |
| 4 | Revisar límites y errores | Ejecutar CA-06 a CA-08 y pruebas de borde | 3 horas |
| 5 | Documentar y ensayar | Repetir la instalación y demostrar el recorrido | 2 horas |

Las horas son estimaciones de planificación. La revisión cruzada con otro participante está pendiente.
