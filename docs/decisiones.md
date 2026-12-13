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

## Registro de decisiones

| ID | Estado | Contexto | Decisión | Alternativa descartada y motivo | Costo |
|---|---|---|---|---|---|
| D-01 | Vigente | El estado puede cambiar | Consultar el registro por código | Preguntar al modelo podría dar un dato inventado | Mantener el registro al día |
| D-02 | Vigente | El manual tiene varias políticas | Recuperar dos fuentes para preguntas dobles | Una fuente omitió un plazo | Enviar más texto a Gemini |
| D-03 | Vigente | Una caída del proveedor interrumpe la demostración | Ofrecer un modo local explícito | Cambiar sin aviso confundiría la evidencia | Mantener dos rutas de respuesta |
| D-04 | Vigente | La interfaz necesita consumir el mismo servicio que las pruebas | Separar interfaz y API | Un proceso único dificulta aislar fallos de red | Operar y comprobar dos servicios |
| D-05 | Vigente | Una cancelación afecta al cliente | Dejarla en revisión | Ejecutarla directamente exige permisos que faltan | Atender la solicitud por otro canal |
