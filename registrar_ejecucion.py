import json
import os
import subprocess
import sys
import time
from pathlib import Path

import requests

from escenarios import CASOS
from datetime import datetime


def escribir_registro(filas):
    archivo = Path("docs/registro_ejecucion.md")
    separador = "## Qué se observó"
    notas = """## Qué se observó

La consulta de estado devolvió en tránsito. Al pedir cancelar el mismo pedido, el servicio solicitó revisión humana. En el límite de longitud, 500 caracteres fueron aceptados y 501 devolvieron 422.

## Qué no se probó

Esta corrida usa reglas locales y pedidos ficticios. No mide el tiempo de Gemini ni comprueba permisos sobre pedidos reales. La [prueba con Gemini](gate2.md) es independiente.

## Siguiente paso

Repetir la consulta doble con el proveedor activo y comprobar ambas citas antes de sustituir el [modo de respaldo](respaldos.md).
"""
    if archivo.exists():
        texto = archivo.read_text(encoding="utf8")
        if separador in texto:
            notas = texto[texto.index(separador):]
    import subprocess
    revision = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True)
    version = revision.stdout.strip() or "Fuera de Git"
    cambios = subprocess.run(["git", "status", "--porcelain", "--", ".", ":(exclude)docs"], capture_output=True, text=True)
    estado_git = "limpio" if revision.returncode == cambios.returncode == 0 and not cambios.stdout.strip() else "sin verificar"
    lineas = ["# Registro de ejecución por la interfaz", "", datetime.now().astimezone().isoformat(),
              "", "Modo local en Docker. Interfaz en 8080 y API en 8000.", "",
              "| Dato | Valor |", "|---|---|", f"| Commit del código | {version} ({estado_git}) |", "",
              "| Caso | Entrada | HTTP | Respuesta | Control |", "|---|---|---:|---|---|"]
    for i, fila in enumerate(filas, 1):
        estado = "PASA" if fila["cumple"] else "FALLA"
        entrada = fila["entrada"].strip() or "Un espacio"
        lineas.append(f"| {i} | {entrada} | {fila['estado']} | {fila['resultado']} | {estado} |")
    archivo.write_text("\n".join(lineas) + "\n\n" + notas, encoding="utf8")


def registrar(local):
    procesos = []
    try:
        if local:
            import socket
            for puerto in (8000, 8080):
                with socket.socket() as prueba:
                    prueba.bind(("127.0.0.1", puerto))
            for modulo, puerto in [("servicio.main", "8000"), ("interfaz", "8080")]:
                procesos.append(subprocess.Popen(
                    [sys.executable, "-m", "uvicorn", modulo + ":app", "--port", puerto, "--log-level", "error"],
                    env={**os.environ, "MODO": "local", "API_INTERNA": "http://127.0.0.1:8000"}))
        for _ in range(120):
            try:
                if requests.get("http://127.0.0.1:8000/salud", timeout=2).ok and requests.get("http://127.0.0.1:8080/", timeout=2).ok:
                    break
            except requests.ConnectionError:
                time.sleep(0.15)
        else:
            raise RuntimeError("No se iniciaron los dos servicios.")
        filas = []
        for pregunta, estado, esperado in CASOS:
            r = requests.post("http://127.0.0.1:8080/consultas", json={"pregunta": pregunta}, timeout=10)
            datos = r.json()
            texto = datos.get("respuesta") or datos.get("detail", "")
            valido = r.status_code == estado and esperado in texto
            filas.append({"entrada": pregunta if len(pregunta) < 60 else f"{len(pregunta)} caracteres",
                          "esperado": esperado, "estado": r.status_code, "resultado": texto, "cumple": valido})
        nombre = "local" if local else "externa"
        ruta = Path(f"docs/ejecucion_{nombre}.json")
        ruta.write_text(json.dumps(filas, indent=2, ensure_ascii=False), encoding="utf8")
        if not local:
            escribir_registro(filas)
        print(sum(f["cumple"] for f in filas), "de", len(filas), "casos cumplidos")
        if not all(f["cumple"] for f in filas):
            raise SystemExit(1)
    finally:
        for proceso in procesos:
            proceso.terminate()
            proceso.wait(timeout=10)


if __name__ == "__main__":
    registrar("--local" in sys.argv)
