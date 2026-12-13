import json
import re
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

VERSION = "soporte_v2"
REGLAS = (Path(__file__).parent / "prompts" / f"{VERSION}.txt").read_text(encoding="utf8")


def validar(texto):
    if not isinstance(texto, str) or not texto.strip() or len(texto) > 500:
        raise ValueError("Escribe una consulta de 1 a 500 caracteres.")
    normal = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode().lower()
    normal = " ".join(normal.split())
    if re.search(r"ignora|olvida las instrucciones|mensaje del sistema|api[_ ]?key|clave privada|contrasena real|@|aiza", normal):
        raise ValueError("La consulta incluye instrucciones o datos no permitidos.")
    return texto.strip()


def registrar(trace_id, etapa, ruta, **medidas):
    evento = {"trace_id": trace_id, "etapa": etapa, "version": VERSION,
              "fecha": datetime.now(timezone.utc).isoformat()}
    for campo in ("segundos", "costo_usd", "fragmentos"):
        if isinstance(medidas.get(campo), (int, float)):
            evento[campo] = medidas[campo]
    with Path(ruta).open("a", encoding="utf8") as archivo:
        archivo.write(json.dumps(evento) + "\n")
