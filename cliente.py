import os
import random
import time

import requests

from src.consumir_api import armar_peticion as preparar, extraer_texto, calcular_costo


URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.1-flash-lite:generateContent"
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY") or os.getenv("API_KEY")
headers = {"Content-Type": "application/json", "x-goog-api-key": GEMINI_API_KEY}
COSTO_POR_1000_TOKENS = 0.00025
costo_total_sesion = 0.0


def armar_peticion(pregunta, system_instruction=""):
    _, cuerpo = preparar(pregunta, system_instruction or "Responde en español y de forma breve.")
    return cuerpo


def enviar_peticion(cuerpo):
    if not headers.get("x-goog-api-key") or headers["x-goog-api-key"] == "tu_llave_aqui":
        raise ValueError("Configura GEMINI_API_KEY en .env.")
    try:
        respuesta = requests.post(URL, json=cuerpo, headers=headers, timeout=10)
    except (requests.Timeout, requests.ConnectionError) as error:
        raise TimeoutError("No se pudo contactar al proveedor.") from error
    if respuesta.status_code in (401, 403):
        raise ValueError("La clave no es válida o no tiene permiso.")
    if respuesta.status_code == 429 or respuesta.status_code >= 500:
        raise TimeoutError("El servicio no está disponible por el momento.")
    respuesta.raise_for_status()
    return respuesta.json()


def con_reintento(funcion, intentos=3, espera_base=2, espera_maxima=30):
    if intentos < 1:
        raise ValueError("Debe haber al menos un intento.")
    for i in range(intentos):
        try:
            return funcion()
        except TimeoutError:
            if i == intentos - 1:
                raise
            espera = min(espera_base * 2 ** i, espera_maxima)
            time.sleep(espera + random.uniform(0, espera / 10))


def registrar_costo(respuesta):
    global costo_total_sesion
    uso = respuesta.get("usageMetadata") or {}
    if "promptTokenCount" in uso and "candidatesTokenCount" in uso:
        costo = calcular_costo(respuesta, 0.25 / 1_000_000, 1.50 / 1_000_000)
    else:
        # Si solo viene el total, se estima con la tarifa de entrada.
        costo = uso.get("totalTokenCount", 0) * COSTO_POR_1000_TOKENS / 1000
    costo_total_sesion += costo
    return costo


def consultar_modelo(pregunta, system_instruction=""):
    cuerpo = armar_peticion(pregunta, system_instruction)
    try:
        respuesta = con_reintento(lambda: enviar_peticion(cuerpo))
    except TimeoutError as error:
        raise RuntimeError("El servicio no respondió tras varios intentos.") from error
    registrar_costo(respuesta)
    return extraer_texto(respuesta)


if __name__ == "__main__":
    try:
        print(consultar_modelo(input("Escribe una pregunta: ")))
        print(f"Costo estimado de la sesión: USD {costo_total_sesion:.8f}")
    except (RuntimeError, ValueError, requests.RequestException) as error:
        print("No se pudo completar la consulta:", error)
