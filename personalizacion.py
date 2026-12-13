from collections import Counter
from pathlib import Path
import json

EJEMPLOS = [
    ("¿Cuánto demora el envío?", "despacho"),
    ("¿Entregan los domingos?", "despacho"),
    ("¿Puedo cambiar mi compra?", "cambio"),
    ("¿Cuántos días tengo para cambiarlo?", "cambio"),
    ("¿Cómo recupero mi contraseña?", "acceso"),
    ("Olvidé mi clave", "acceso"),
    ("¿Dónde está el PED-1001?", "estado"),
    ("¿Ya salió mi pedido?", "estado"),
    ("Quiero cancelar la compra", "revision"),
    ("Necesito anular mi pedido", "revision"),
]


def preparar():
    filas = []
    for pregunta, categoria in EJEMPLOS:
        salida = json.dumps({"categoria": categoria})
        filas.append({"messages": [
            {"role": "system", "content": "Clasifica el mensaje de soporte y responde en JSON."},
            {"role": "user", "content": pregunta},
            {"role": "assistant", "content": salida},
        ]})
    return filas


def validar(filas):
    conteos = Counter()
    preguntas = set()
    for fila in filas:
        mensajes = fila["messages"]
        if [m["role"] for m in mensajes] != ["system", "user", "assistant"]:
            raise ValueError("Revisa el orden de los mensajes.")
        texto = mensajes[1]["content"].strip().lower()
        if not texto or texto in preguntas:
            raise ValueError("Pregunta repetida o vacía.")
        preguntas.add(texto)
        categoria = json.loads(mensajes[2]["content"])["categoria"]
        if categoria not in {"cambio", "acceso", "estado", "despacho", "revision"}:
            raise ValueError("Categoría desconocida.")
        conteos[categoria] += 1
    return dict(conteos)


if __name__ == "__main__":
    ejemplos = preparar()
    print(validar(ejemplos))
    ruta = Path(__file__).with_name("ejemplos.jsonl")
    ruta.write_text("".join(json.dumps(f, ensure_ascii=False) + "\n" for f in ejemplos), encoding="utf8")
