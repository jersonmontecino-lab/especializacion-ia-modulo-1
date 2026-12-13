import json
from pathlib import Path


def recomendar_estrategia(respuestas):
    puntos = {"RAG": 0, "Ajuste completo": 0, "PEFT": 0}
    if respuestas["informacion_cambia_seguido"]:
        puntos["RAG"] += 3
    if respuestas["problema_de_formato_o_tono"]:
        puntos["PEFT"] += 2
        puntos["Ajuste completo"] += 1
    if respuestas["dataset_grande_y_de_calidad"]:
        puntos["Ajuste completo"] += 2
        puntos["PEFT"] += 1
    if respuestas["presupuesto_limitado_o_iterar_rapido"]:
        puntos["RAG"] += 2
        puntos["PEFT"] += 1
    if respuestas["necesita_multiples_variantes"]:
        puntos["PEFT"] += 2
    return puntos, [nombre for nombre in puntos if puntos[nombre] == max(puntos.values())]


if __name__ == "__main__":
    casos = json.loads(Path("resultados_metricas.json").read_text(encoding="utf8"))
    ejemplos = Path("ejemplos.jsonl").read_text(encoding="utf8").splitlines()
    fallos = sum(not c["respuesta"].strip() or len(c["respuesta"].split()) > 25
                  or "\n" in c["respuesta"] for c in casos)
    respuestas = {
        "informacion_cambia_seguido": False,
        "problema_de_formato_o_tono": fallos >= 3,
        "dataset_grande_y_de_calidad": False,
        "presupuesto_limitado_o_iterar_rapido": True,
        "necesita_multiples_variantes": False,
    }
    puntos, ganadoras = recomendar_estrategia(respuestas)
    if ganadoras != ["RAG"] or len(casos) != 20 or len(ejemplos) >= 200:
        raise ValueError("Hay que revisar la decisión con la nueva evidencia.")
    tabla = "\n".join(f"- {nombre} obtuvo {valor} punto{'s' if valor != 1 else ''}." for nombre, valor in puntos.items())
    documento = f"""# Decisión de personalización

## 1. El problema

El asistente debe responder preguntas de soporte y señalar de qué documento obtuvo cada plazo. Si alguien pide a la vez un cambio y el tiempo de entrega, hacen falta dos fuentes. Con una sola [faltó parte de la respuesta](docs/recuperacion.md).

## 2. Resultado del método de decisión

{tabla}

La pauta del bloque 30 se aplicó con estos cinco criterios.

- No hay tres meses de historial que acrediten cambios mensuales del manual. Dejé ese criterio en falso de forma provisional.
- En [20 respuestas](resultados_metricas.json), {fallos} incumplieron el formato breve de una línea, con contenido y hasta 25 palabras. El umbral es 3. Esta comprobación no evalúa si los datos son correctos.
- Hay {len(ejemplos)} ejemplos simulados, por debajo de los 200 etiquetados de la pauta.
- La corrección debe poder probarse el mismo día. Eso suma dos puntos a RAG y uno a PEFT.
- Se necesita una sola versión en español para soporte.

## 3. Técnica elegida y por qué

Elegí RAG. Permite corregir un párrafo del manual, actualizar su índice y repetir la consulta. Un ajuste de pesos o adaptadores exigiría preparar ejemplos, entrenar y mantener nuevas versiones cada vez que cambie el comportamiento esperado. La [comparación complementaria](docs/personalizacion.md) pondera la facilidad de actualizar y citar las fuentes por separado.

## 4. Qué necesitaría para ejecutarla

La prueba usa tres documentos, Chroma y Gemini. Para operar con clientes reales harían falta políticas vigentes, responsables de actualizarlas y un conjunto de preguntas que cubra excepciones. Hay que considerar la preparación del manual, el costo de generar vectores y respuestas y el mantenimiento del índice. Para estudiar entrenamiento faltan como mínimo {200-len(ejemplos)} ejemplos adicionales y validar las etiquetas existentes.
"""
    Path("decision_personalizacion.md").write_text(documento, encoding="utf8")
    print(tabla)
