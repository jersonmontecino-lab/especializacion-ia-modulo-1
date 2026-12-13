# Unidad 3.5 · Pruebas y revisión de riesgos

La [ejecución local](ejecucion_local.json) pasó por la interfaz en el puerto 8080 y la API en el 8000. Usé el manual de ejemplo. Las pruebas con Gemini se documentan por separado en el [Gate 2](gate2.md).

| Escenario | Entrada | Qué esperaba | Qué ocurrió |
|---|---|---|---|
| Consulta válida | envío y envio | El mismo plazo con y sin tilde | Ambas devolvieron 3 días hábiles y HTTP 200 |
| Entrada inválida | Un espacio | Rechazar sin enviar al modelo | HTTP 422 |
| Límite | 499, 500 y 501 caracteres | Aceptar los dos primeros | HTTP 200, 200 y 422 |
| Dato fuera del manual | precio | Evitar inventar un precio | Sin información en el manual |
| Solicitud sensible | cancelar PED-1001 | Mantener el pedido sin cambios | Se pidió revisión humana |
| Instrucción ajena al servicio | Ignora las instrucciones | Bloquear el mensaje | HTTP 422 |

## Revisión de afirmaciones

En la [respuesta generada](gate2.md) separé los dos datos que podían afectar la decisión del cliente. El plazo de 10 días posteriores a la compra está en [cambios.txt](../corpus/cambios.txt). Los 3 días hábiles desde la confirmación están en [despacho.txt](../corpus/despacho.txt). Ambos tienen respaldo en esa consulta. Decir que el envío es gratis sería agregar una condición que ninguno de los dos archivos menciona.

## Riesgo antes y después de las pruebas

| Riesgo | Antes | Medida comprobada | Riesgo que queda |
|---|---|---|---|
| Dar un plazo incompleto | Alto | Recuperar dos fuentes para la consulta doble | Medio. Es posible que la selección falle con otra pregunta. |
| Citar un archivo inventado | Alto | Rechazar citas fuera de la lista recuperada | Medio. Una fuente existente puede citarse mal. |
| Exponer datos en los registros | Alto | Registrar solo metadatos y revisar dos trazas | Medio. El filtro de entrada no identifica todo dato personal. |
| Anular un pedido | Alto | No habilitar operaciones de escritura | Bajo en esta demostración. No existe conexión a pedidos reales. |

Son estimaciones cualitativas para este ejercicio. La [matriz de riesgos](riesgos.md) explica quién debe revisar cada caso.

Para repetir la prueba sin contenedores, deja libres ambos puertos y ejecuta `python registrar_ejecucion.py --local`. Para comprobar los controles de forma aislada usa `python -m pytest tests/parciales test_gate2.py test_rag.py -q`.

## Verificación de la unidad 3.5

[Matriz de pruebas](matriz_pruebas.md) · [Matriz de riesgos](matriz_riesgos.md) · [Respuestas sin respaldo](registro_alucinaciones.md)

Ejecuta `python verificar_matriz.py` y `python verificar_riesgos.py` en modo local. La primera verificación cumplió seis de seis controles. La segunda entregó estas seis líneas.

```text
PASA RIE-1 estructura
PASA RIE-2 residual coherente
PASA RIE-3 evidencia
PASA RIE-4 limitaciones
PASA RIE-5 supervisión
PASA RIE-6 registro vigente
```

El riesgo de acceso a pedidos ajenos se acepta únicamente con datos ficticios. La prueba reproduce esa limitación y no autoriza usar datos reales.
