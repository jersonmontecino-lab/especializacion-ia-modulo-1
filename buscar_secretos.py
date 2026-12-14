import re
import subprocess
from pathlib import Path

if __name__ == "__main__":
    archivos = subprocess.check_output(["git", "ls-files", "-z"]).decode().split("\0")
    pendientes = []
    for nombre in filter(None, archivos):
        ruta = Path(nombre)
        if ruta.is_dir():  # un submódulo: tiene su propio buscar_secretos.py
            continue
        if ruta.name == ".env" or re.search(rb"AIza[\w-]{35}|ghp_[a-zA-Z0-9]{36}|-{5}BEGIN PRIVATE KEY-{5}", ruta.read_bytes()):
            pendientes.append(nombre)
    if pendientes:
        raise SystemExit("Revisar archivos " + str(pendientes))
    print("Sin coincidencias en los patrones de credenciales revisados.")
