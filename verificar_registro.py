import json
import hashlib
import sys
from pathlib import Path

ARCHIVOS = ["compose.yaml", "Dockerfile", ".dockerignore", "requirements.txt", "interfaz.py",
            "registrar_ejecucion.py", "escenarios.py", "servicio_rag.py", "cliente.py", "indice.py", "seguridad.py",
            "src/consumir_api.py", "prompts/soporte_v2.txt", "docs/ejecucion_externa.json"]


def huella():
    archivos = [Path(nombre) for nombre in ARCHIVOS]
    archivos.extend(Path("servicio").glob("*.py"))
    archivos.extend(Path("corpus").glob("*.txt"))
    resumen = hashlib.sha256()
    for archivo in sorted(archivos, key=lambda p: p.as_posix()):
        resumen.update(archivo.as_posix().encode())
        resumen.update(archivo.read_text(encoding="utf8").encode())
    return resumen.hexdigest()


if __name__ == "__main__":
    registro = json.loads(Path("docs/ejecucion_externa.json").read_text(encoding="utf8"))
    if len(registro) != 12 or not all(fila["cumple"] for fila in registro):
        raise SystemExit("Faltan escenarios correctos.")
    ruta = Path("docs/huella.txt")
    if "--guardar" in sys.argv:
        ruta.write_text(huella() + "\n", encoding="utf8")
    if ruta.read_text(encoding="utf8").strip() != huella():
        raise SystemExit("El código o la evidencia cambiaron.")
    print("El registro coincide con el código comprobado.")
