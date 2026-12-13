import json
import time
from pathlib import Path

from prompts.banco import BANCO_DE_PROMPTS
from src.consumir_api import armar_peticion, enviar_peticion, extraer_texto, parsear_respuesta_json


def validar(datos, prompt):
    tipos = {"STRING": str, "INTEGER": int, "BOOLEAN": bool}
    campos = prompt["response_schema"]["properties"]
    for k in prompt["claves_esperadas"]:
        if k not in datos or type(datos[k]) is not tipos[campos[k]["type"]]:
            raise ValueError(f"Falta {k} o tiene un tipo incorrecto.")


def ejecutar():
    registro = {}
    for prompt in BANCO_DE_PROMPTS:
        resultados = []
        for i in range(3):
            url, body = armar_peticion(prompt["ejemplo_usuario"], prompt["system_instruction"],
                                       prompt.get("response_schema"))
            try:
                respuesta = enviar_peticion(url, body)
                datos = parsear_respuesta_json(extraer_texto(respuesta))
                validar(datos, prompt)
                resultados.append({"valido": True, "datos": datos})
            except (ValueError, RuntimeError) as error:
                resultados.append({"valido": False, "error": str(error)})
            print(prompt["nombre"], i + 1, resultados[-1], flush=True)
            time.sleep(1)
        exitos = sum(r["valido"] for r in resultados)
        registro[prompt["nombre"]] = {"exitos": exitos, "intentos": 3, "detalle": resultados}
        print(f"{prompt['nombre']}: {exitos}/3 respuestas válidas")
    ruta = Path(__file__).with_name("registro_resultados.json")
    ruta.write_text(json.dumps(registro, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    ejecutar()
