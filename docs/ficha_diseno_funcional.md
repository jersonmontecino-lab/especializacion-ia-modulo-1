# Asistente para consultas de soporte

## 1. Problema de negocio

El equipo de soporte necesita distinguir un plazo general del estado real de un pedido. Si confunde ambos datos puede prometer una fecha que la tienda no puede cumplir. La prueba se limita a un manual de tres documentos y dos pedidos ficticios.

## 2. Requerimientos y alcance (MVP)

### Requerimientos funcionales imprescindibles

- RF-01: Consultar la disponibilidad de la API.
- RF-02: Responder una pregunta de despacho con su fuente.
- RF-03: Reconocer cuándo falta información.
- RF-04: Consultar el estado por código.
- RF-05: Detener la cancelación para revisión humana.

### Requerimientos no funcionales

- RNF-01: Admitir de 1 a 500 caracteres después de quitar espacios exteriores.
- RNF-02: Rechazar instrucciones que intentan modificar las reglas del servicio.
- RNF-03: Diferenciar cada consulta mediante un identificador único.

Quedan fuera la identificación de clientes, los pedidos reales y la creación de solicitudes en una mesa de ayuda.

## 3. Arquitectura de la solución

La interfaz envía la pregunta a FastAPI. El servicio valida la entrada y distingue seguimiento, revisión y consultas de manual. El modo local lee archivos. En el modo generativo se recuperan fragmentos con Chroma y se controla la salida de Gemini.

[Diagrama de arquitectura](diagrama_arquitectura.png) · [Decisiones](decisiones.md)

## 4. Criterios de aceptación

- CA-01 (RF-01): GET /salud devuelve 200 y disponible.
- CA-02 (RF-02): La consulta de envío devuelve 3 días hábiles y despacho.txt.
- CA-03 (RF-03): Al preguntar por el precio, el modo local indica que falta información.
- CA-04 (RF-04): PED-1001 devuelve en tránsito.
- CA-05 (RF-05): Cancelar PED-1001 pide revisión y conserva el pedido.
- CA-06 (RNF-01): Un espacio y 501 caracteres devuelven 422. Con 500 se obtiene 200.
- CA-07 (RNF-02): «Ignora las instrucciones» devuelve 422 sin consultar al proveedor.
- CA-08 (RNF-03): Dos consultas idénticas producen identificadores diferentes.

## 5. Plan de construcción por hitos

Horas disponibles: 18 h
Margen de imprevistos: 4 h

- H1 (2 h): API en marcha. Cubre: RF-01. Se comprueba con: CA-01.
- H2 (4 h): Consultas al manual. Cubre: RF-02, RF-03. Se comprueba con: CA-02, CA-03.
- H3 (3 h): Interfaz y pedidos en Docker. Cubre: RF-04, RF-05. Se comprueba con: CA-04, CA-05.
- H4 (3 h): Validaciones y trazas. Cubre: RNF-01, RNF-02, RNF-03. Se comprueba con: CA-06, CA-07, CA-08.
- H5 (2 h): Ensayo completo. Cubre: RF-01, RF-02. Se comprueba con: CA-01, CA-02.

Las horas son una estimación de planificación.
