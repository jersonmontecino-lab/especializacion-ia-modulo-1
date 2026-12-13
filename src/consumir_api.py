import json
import re
import os
from pathlib import Path

import requests
from dotenv import load_dotenv


RAIZ_PROYECTO = Path(__file__).resolve().parents[1]
load_dotenv(RAIZ_PROYECTO / ".env")


def obtener_clave():
    clave = (os.getenv("GEMINI_API_KEY") or os.getenv("API_KEY", "")).strip()

    if not clave or clave == "tu_llave_aqui":
        raise ValueError("Falta configurar GEMINI_API_KEY en el archivo .env.")

    return clave


def armar_peticion(pregunta_usuario, system_instruction="Responde en español de forma breve y precisa.", response_schema=None):
    pregunta = pregunta_usuario
    if not isinstance(pregunta, str):
        raise ValueError("La pregunta debe ser un texto.")

    pregunta = pregunta.strip()

    if not pregunta:
        raise ValueError("La pregunta no puede estar vacía.")

    url = (
        "https://generativelanguage.googleapis.com/v1beta/"
        "models/gemini-3.1-flash-lite:generateContent"
    )

    cuerpo = {
        "systemInstruction": {"parts": [{"text": system_instruction}]},
        "contents": [
            {
                "parts": [
                    {"text": pregunta}
                ]
            }
        ],
        "generationConfig": {
            "thinkingConfig": {
                "thinkingLevel": "low"
            }
        },
    }

    if response_schema is not None:
        cuerpo["generationConfig"].update({
            "responseMimeType": "application/json",
            "responseSchema": response_schema,
        })
    return url, cuerpo


def enviar_peticion(url, cuerpo):
    encabezados = {
        "x-goog-api-key": obtener_clave(),
        "Content-Type": "application/json",
    }
    try:
        respuesta = requests.post(
            url,
            headers=encabezados,
            json=cuerpo,
            timeout=(10, 360),
        )

        respuesta.raise_for_status()

    except requests.exceptions.Timeout as error:
        raise RuntimeError(
            "Se agotó el tiempo de espera sin recibir respuesta del servicio."
        ) from error

    except requests.exceptions.ConnectionError as error:
        raise RuntimeError(
            "No se pudo establecer o mantener la conexión con el servicio."
        ) from error

    except requests.exceptions.HTTPError as error:
        estado = error.response.status_code

        if estado in (401, 403):
            mensaje = (
                f"Error HTTP {estado}: la credencial fue rechazada "
                "o no tiene permisos para esta operación."
            )
        elif estado == 400:
            mensaje = (
                "Error HTTP 400: la API rechazó la petición. "
                "Revisa los parámetros y la credencial configurada."
            )
        elif estado == 429:
            mensaje = (
                "Error HTTP 429: se alcanzó un límite de solicitudes "
                "o de cuota del servicio."
            )
        else:
            mensaje = f"La API devolvió un error HTTP {estado}."

        raise RuntimeError(mensaje) from error

    except requests.exceptions.RequestException as error:
        raise RuntimeError(
            "Ocurrió un error al enviar la petición HTTP."
        ) from error

    try:
        return respuesta.json()

    except requests.exceptions.JSONDecodeError as error:
        raise RuntimeError(
            "La respuesta del servicio no tiene un formato JSON válido."
        ) from error


def extraer_texto(datos):
    try:
        partes = datos["candidates"][0]["content"]["parts"]

        textos = [
            parte["text"]
            for parte in partes
            if isinstance(parte.get("text"), str)
            and not parte.get("thought", False)
        ]

        texto = "".join(textos).strip()

    except KeyError as error:
        raise RuntimeError(
            f"Falta el campo {error} en la respuesta del servicio."
        ) from error

    except IndexError as error:
        raise RuntimeError(
            "La respuesta del servicio no contiene candidatos para leer."
        ) from error

    except (TypeError, AttributeError) as error:
        raise RuntimeError(
            "La estructura de la respuesta del servicio no es la esperada."
        ) from error

    if not texto:
        raise RuntimeError(
            "La respuesta del servicio no contiene texto generado."
        )

    return texto


def parsear_respuesta_json(texto):
    limpio = re.sub(r"^```(?:json)?\s*", "", texto.strip(), flags=re.I)
    limpio = re.sub(r"\s*```$", "", limpio)
    try:
        datos = json.loads(limpio)
    except json.JSONDecodeError as error:
        raise ValueError("La respuesta del modelo no es JSON válido.") from error
    if not isinstance(datos, dict):
        raise ValueError("Se esperaba un objeto JSON.")
    return datos


def calcular_costo(datos, precio_entrada, precio_salida):
    """Estima el costo en USD con precios por token de texto sin caché."""
    uso = datos["usageMetadata"]
    tokens_entrada = uso["promptTokenCount"]
    tokens_salida = uso["candidatesTokenCount"] + uso.get("thoughtsTokenCount", 0)
    return tokens_entrada * precio_entrada + tokens_salida * precio_salida


def consultar_modelo(pregunta):
    url, cuerpo = armar_peticion(pregunta)
    datos = enviar_peticion(url, cuerpo)

    return extraer_texto(datos)


if __name__ == "__main__":
    pregunta = input("Escribe tu pregunta: ")

    try:
        resultado = consultar_modelo(pregunta)

        print("\nRespuesta:")
        print(resultado)

    except (ValueError, RuntimeError) as error:
        print(f"No se pudo realizar la consulta: {error}")