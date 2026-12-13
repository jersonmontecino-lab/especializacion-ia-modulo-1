# Cómo abrir el asistente

Desde la raíz del proyecto, instala las dependencias con `python -m pip install -r requirements.txt`. Abre dos terminales con el mismo entorno virtual.

1. En la primera ejecuta `python -m uvicorn servicio.main:app --port 8000`.
2. En la segunda ejecuta `python -m uvicorn interfaz:app --port 8080`.
3. Abre [la interfaz](http://127.0.0.1:8080) y escribe «¿Cuánto demora el envío?». Debes ver 3 días hábiles y la fuente despacho.txt.
4. Para detener cada proceso, usa Ctrl+C en su terminal.

El modo local consulta reglas y archivos de ejemplo. Para usar Gemini en el servidor Python configura la clave en .env, ejecuta `python indice.py` y define `$env:MODO="gemini"` en la primera terminal antes de iniciar la API. Las consultas reales usan saldo. Para volver al modo local, establece `$env:MODO="local"` y reinicia el servicio.

## Alternativa con Docker

El archivo [compose.yaml](../compose.yaml) conecta la interfaz con la API interna mediante http://api:8000. Los dos puertos publicados solo escuchan en el equipo local. La imagen usa una lista explícita de archivos y excluye las credenciales y el índice local. Esta composición está configurada para el manual de ejemplo sin llamadas externas.

Con ambas terminales anteriores detenidas, ejecuta lo siguiente.

```powershell
docker compose config --quiet
docker compose up -d --build --wait
docker compose ps
python registrar_ejecucion.py
docker compose down
```

La validación del archivo de configuración terminó con código 0. El motor de Docker Desktop no estaba disponible al intentar levantar los servicios. Queda pendiente comprobar el arranque de los contenedores, su estado y las consultas a través de esa red. Los resultados locales se guardan por separado.
