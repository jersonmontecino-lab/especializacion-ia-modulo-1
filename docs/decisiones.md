# Decisiones y límites de la aplicación

## Por qué separé los pedidos del manual

Para saber si PED-1001 está en tránsito basta consultar el registro. Si la pregunta es sobre plazos, conviene mostrar la política que respalda la respuesta. Separar ambas operaciones evita pedirle al modelo que invente el estado de una compra.

## Qué cambia al activar Gemini

La demostración local lee el manual por palabras clave. Es rápida y permite repetir las pruebas sin pagar consultas. Puede fallar ante sinónimos. El modo Gemini busca dos párrafos por similitud y usa su contenido para generar una respuesta con citas. Requiere conexión, una clave y un índice actualizado. La [comparación](recuperacion.md) muestra el efecto de usar una o dos fuentes.

Usé dos servicios para poder probar la API sin abrir el navegador y después usar las mismas consultas desde la interfaz. El navegador solo se comunica con la interfaz. La clave del proveedor se configura en el servidor para las pruebas generativas.

## Qué falta para usarlo con clientes

El registro contiene dos pedidos ficticios. Antes de usar datos reales hay que identificar al usuario, comprobar que el pedido le pertenece y disponer de un canal para que un ejecutivo reciba las solicitudes. El programa avisa cuando se requiere revisión. No crea un caso ni modifica un pedido.

## Prueba de transferencia

Desde una copia nueva, sigue la [instalación](../README.md#instalación), ejecuta las [pruebas](calidad.md) y compara una consulta con los [ejemplos de la API](api.md). Para probar desde el navegador sigue la [guía de arranque](despliegue.md). La revisión por un compañero sigue pendiente.
