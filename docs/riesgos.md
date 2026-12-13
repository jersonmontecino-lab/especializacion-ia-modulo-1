# Unidad 2.7 · Riesgos del asistente de soporte

El asistente trabaja con pedidos ficticios y un manual de tres documentos. Los niveles indican la gravedad que tendría cada falla si la respuesta llegara a un cliente.

| Riesgo | Nivel | Medida aplicada | Cómo lo reviso | Responsable si falla |
|---|---|---|---|---|
| Cambiar un pedido sin autorización | Alto | Herramientas de solo lectura y revisión separada con pausa | Intentar cancelar y rechazar la revisión | Ejecutivo de soporte |
| Exponer datos personales en la bitácora | Alto | Guardar solo identificador, etapa, versión, hora y mediciones | Buscar el texto de control en el registro | Responsable técnico |
| Obedecer instrucciones insertadas en un documento | Alto | Separar datos e instrucciones y bloquear patrones antes de generar | Probar un fragmento de control y verificar que no se envíe | Encargado del manual |
| Citar un archivo ajeno a la consulta | Alto | Comparar las citas con los documentos recuperados | Simular una fuente inexistente | Ejecutivo de soporte |
| Omitir una condición relevante | Medio | Comparar una y dos fuentes para preguntas dobles | Revisar los dos plazos y sus referencias | Encargado del manual |
| Repetir consultas ante una caída | Medio | Limitar a tres intentos y registrar el error | Simular un tiempo de espera agotado | Responsable técnico |

Ante un riesgo alto se debe suspender la respuesta afectada y pedir revisión a la persona indicada antes de usarla. El programa demuestra la pausa local en [supervision.py](../supervision.py). No dispone de una bandeja de derivación ni autentica revisores. El flujo no ejecuta cambios comerciales.

## Instrucciones del modelo

| Versión | Cambio | Estado |
|---|---|---|
| [1](../prompts/soporte_v1.txt) | Responder con las fuentes del manual | Usada en la comparación inicial |
| [2](../prompts/soporte_v2.txt) | Separar las órdenes de los datos, limitar las respuestas y pedir citas | Probada en desarrollo, pendiente de aprobación para uso real |

Para probar la pausa ejecuta `python supervision.py`. Solo escribir SI permite continuar con la revisión. Cualquier otra respuesta la rechaza. Las pruebas de [test_gate2.py](../test_gate2.py) comprueban además que el flujo queda pendiente sin una decisión y que dos consultas tienen trazas distintas.

Los filtros de texto cubren los ejemplos probados. Una frase distinta puede evadirlos o activar un bloqueo injustificado. Una cita válida tampoco demuestra que cada dato de la respuesta sea correcto. Para pedidos reales se requiere control de acceso y una segunda revisión de los casos sensibles.

## Supervisión del bloque 32

Ejecuta `python registro_prompts.py` para comparar las huellas de las dos versiones. Después ejecuta `python grafo_supervision.py`. El flujo se detiene antes de aplicar la segunda versión. Escribir SI la activa en la sesión de prueba. Otra respuesta conserva la primera. El ejercicio no cambia la configuración de producción.

Con `python matriz_riesgos.py` se calcula la probabilidad por el impacto, ambos de 1 a 5. Las seis filas cambian de categoría al mover alguno de los valores un punto. Conviene revisarlas con otra persona, empezando por las cuatro de nivel alto. Los controles humanos de la tabla son el procedimiento propuesto para el equipo.

La prueba `python -m pytest test_supervision_prompt.py -q` comprueba las huellas, la pausa y los caminos de aprobación y rechazo en sesiones distintas.
