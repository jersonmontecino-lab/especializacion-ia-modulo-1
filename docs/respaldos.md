# Demostración con el manual local

La composición define `MODO=local`. En este modo, el servicio usa reglas y archivos del manual en lugar de recuperar vectores y consultar a Gemini. Los pedidos son ficticios en ambos modos. El campo `modo` de cada respuesta identifica cómo se procesó.

Para usar la integración real sigue la [guía de ejecución en Python](despliegue.md). El cambio es explícito. Un fallo del proveedor no activa una sustitución silenciosa.

Para retirar el respaldo en una demostración con el modelo, primero hay que tener el índice al día, la clave configurada y una consulta real con las dos fuentes y tiempos aceptables. Se conserva la [prueba independiente](gate2.md) para comparar.
