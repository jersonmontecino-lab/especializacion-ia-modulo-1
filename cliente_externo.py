import sys

import requests

from casos import CASOS, cumple


def ejecutar(base="http://127.0.0.1:8000"):
    filas = []
    for codigo, metodo, ruta, cuerpo, estado, texto in CASOS:
        respuesta = requests.request(metodo, base + ruta, json=cuerpo, timeout=10)
        resultado = "PASA" if cumple(respuesta, estado, texto) else "FALLA"
        filas.append((codigo, metodo, ruta, estado, respuesta.status_code, resultado))
    return filas


if __name__ == "__main__":
    filas = ejecutar(*sys.argv[1:])
    for fila in filas:
        print(*fila)
    sys.exit(int(any(f[-1] != "PASA" for f in filas)))
