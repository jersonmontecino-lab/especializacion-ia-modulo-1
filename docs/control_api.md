# Comprobación de la API

Con Docker en marcha y el modo local activo, ejecuta los tres comandos desde la carpeta del proyecto.

```powershell
python -m pytest tests/test_api.py -q
python cliente_externo.py
python registrar_pruebas.py
```

La [tabla](../casos.py) define cuatro peticiones válidas y seis inválidas. El cliente comprueba el estado HTTP y el contenido de la respuesta. El [registro](registro_pruebas.md) corresponde al servicio en el puerto 8000.

## Fallos provocados en copias de prueba

| Cambio aislado | Caso | Resultado interno | Resultado externo en el puerto 18477 |
|---|---|---|---|
| Aceptar campos extra | I-06 | 1 fallo y 9 aciertos | Llegó 200 cuando correspondía 422 |
| Cambiar el mensaje de pedido inexistente | I-01 | 1 fallo y 9 aciertos | Se recibió 404 pero el texto era incorrecto |

La aplicación original siguió en el puerto 8000. Al repetir la prueba con ella pasaron los diez casos. La segunda comprobación explica por qué hay que validar también el mensaje.
