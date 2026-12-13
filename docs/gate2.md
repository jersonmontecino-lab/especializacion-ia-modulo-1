# Gate 2 · Asistente de soporte

El servicio busca en un manual de ejemplo antes de responder. Para revisar el funcionamiento usé una pregunta que necesita dos documentos.

**Pregunta**  
¿Qué plazo tengo para cambios y cuánto demora la entrega?

**Respuesta recibida de Gemini**  
El plazo para solicitar un cambio es de 10 días posteriores a la compra [cambios.txt]. Por otro lado, la entrega demora 3 días hábiles a partir de la confirmación de la compra [despacho.txt].

La [traza de la ejecución](traza.jsonl) registró 6,388 segundos en la búsqueda y 6,799 en generación. El costo estimado de generación fue de USD 0,00030775. Los plazos coinciden con [cambios](../corpus/cambios.txt) y [despacho](../corpus/despacho.txt).

## Cómo comprobar cada parte

| Revisión | Ejecución o evidencia |
|---|---|
| Cliente y errores de red | `python -m pytest test_cliente.py -q` |
| Clasificación y memoria | `python -m pytest test_cadena.py test_agente.py -q` |
| Persistencia | Ejecutar `python indice.py` dos veces sin cambiar los documentos. La segunda vez debe indicar cero actualizaciones. |
| Recuperación y costo | [Resultados con una y dos fuentes](recuperacion.md) |
| Instrucciones y riesgos | [Matriz y versiones](riesgos.md) |
| Revisión humana y trazas | `python -m pytest test_gate2.py -v` |

## Repetir la consulta

Después de [instalar el proyecto](../README.md#instalación) y configurar la clave, ejecuta desde la raíz lo siguiente.

```powershell
python indice.py
python -c "from servicio_rag import abrir_indice, consultar; print(consultar(abrir_indice(), '¿Qué plazo tengo para cambios y cuánto demora la entrega?', 2))"
python -m pytest -q
```

La primera indexación y la consulta usan la API. El formato de la respuesta puede variar. En el entorno de prueba pasaron 46 casos. Chroma emitió una advertencia por una función que Python retirará en una versión futura.

La revisión humana se demuestra por separado. El programa no autoriza reembolsos ni cambia registros. Las pruebas locales no acreditan una evaluación del instructor.

## Evidencias por bloque

- [Mediciones con tres y seis fragmentos](recuperacion.md) y [registro por consulta](../registros_latencia_costo.jsonl).
- [Decisión según los cinco criterios del curso](../decision_personalizacion.md).
- [Límites del agente](../limites_autonomia_agente.md) y [riesgos](riesgos.md).
- [Versiones](../registro_prompts.py), [pausa para aprobación](../grafo_supervision.py) y [matriz](../matriz_riesgos.py).
