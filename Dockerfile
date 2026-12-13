FROM python:3.14-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY servicio/ servicio/
COPY src/ src/
COPY corpus/ corpus/
COPY prompts/soporte_v2.txt prompts/
COPY interfaz.py cliente.py servicio_rag.py seguridad.py indice.py ./
USER 1000
CMD ["python","-m","uvicorn","servicio.main:app","--host","0.0.0.0","--port","8000"]
