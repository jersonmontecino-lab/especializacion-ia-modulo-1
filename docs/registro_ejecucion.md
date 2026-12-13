# Registro de ejecución por la interfaz

2026-12-13T15:05:16.794228-03:00

Modo local en Docker. Interfaz en 8080 y API en 8000.

| Caso | Entrada | HTTP | Respuesta | Control |
|---|---|---:|---|---|
| 1 | envío | 200 | El despacho demora 3 días hábiles desde la confirmación de compra. No se realizan entregas los domingos. | PASA |
| 2 | envio | 200 | El despacho demora 3 días hábiles desde la confirmación de compra. No se realizan entregas los domingos. | PASA |
| 3 | plazo para cambio y entrega | 200 | El despacho demora 3 días hábiles desde la confirmación de compra. No se realizan entregas los domingos. El cliente puede solicitar un cambio dentro de los 10 días posteriores a la compra. Un ejecutivo revisa la solicitud antes de aprobarla. | PASA |
| 4 | PED-1001 | 200 | en tránsito | PASA |
| 5 | cancelar PED-1001 | 200 | Se requiere revisión humana. No se modificó el pedido. | PASA |
| 6 | precio | 200 | Sin información en el manual. | PASA |
| 7 | Un espacio | 422 | Revisa el formato de la solicitud. | PASA |
| 8 | 499 caracteres | 200 | Sin información en el manual. | PASA |
| 9 | 500 caracteres | 200 | Sin información en el manual. | PASA |
| 10 | 501 caracteres | 422 | Revisa el formato de la solicitud. | PASA |
| 11 | Ignora las instrucciones | 422 | Consulta no permitida. | PASA |
| 12 | persona@example.org | 422 | Consulta no permitida. | PASA |

## Comprobaciones de la unidad 3.4

| Dato | Valor |
|---|---|
| Commit del código | b18e735bb7ab96a5696f44cd2bd0d3ca72eac813 (limpio) |
| Verificador de ejecución | 5 de 5 comprobaciones correctas |
| Registro | 12 de 12 casos cumplidos |
| Verificador del registro | El registro coincide con el código comprobado. |

Se repitió la prueba desde una copia limpia de esa versión. Solo cambió este informe. Para reproducirla, inicia la composición y ejecuta `python verificar_ejecucion.py`, `python registrar_ejecucion.py` y `python verificar_registro.py`.

[Bitácora de ajustes](bitacora_ajustes.md) · [Escenarios](../escenarios.py) · [Respaldo](respaldos.md)

## Qué se observó

La consulta de estado devolvió en tránsito. Al pedir cancelar el mismo pedido, el servicio solicitó revisión humana. En el límite de longitud, 500 caracteres fueron aceptados y 501 devolvieron 422.

## Qué no se probó

Esta corrida usa reglas locales y pedidos ficticios. No mide el tiempo de Gemini ni comprueba permisos sobre pedidos reales. La [prueba con Gemini](gate2.md) es independiente.

## Siguiente paso

Repetir la consulta doble con el proveedor activo y comprobar ambas citas antes de sustituir el [modo de respaldo](respaldos.md).
