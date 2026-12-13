# Pruebas de fallos en tres copias aisladas

Se usó una copia distinta para cada cambio y se confirmó el cambio localmente antes de ejecutar la comprobación. Las modificaciones de prueba quedaron fuera de la rama de entrega.

| Cambio | Comando | Resultado observado |
|---|---|---|
| Cambiar disponible por detenido en el respaldo | `python ensayo_demo.py --comprobar` | Las ocho consultas funcionaron y el programa rechazó el respaldo desactualizado |
| Cambiar el estado de PED-1001 a en revisión | `python -m pytest tests/test_api.py -q` | Falló V-02 y pasaron los otros nueve casos |
| Renombrar la ruta de consultas | `python -m pytest tests/test_api.py -q` | Fallaron cinco pruebas y pasaron cinco |

Los dos cambios del servicio afectan la condición indispensable NC-2. Se ejecutaron las comprobaciones afectadas en cada copia, sin recalcular una nota. La ejecución completa en Docker corresponde al código sin estos fallos.
