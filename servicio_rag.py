import re
from uuid import uuid4
from seguridad import validar, registrar, REGLAS
import json
from time import perf_counter

from cliente import armar_peticion, con_reintento, enviar_peticion, extraer_texto, calcular_costo
from indice import abrir_indice, representar


def recuperar(coleccion, pregunta, k=1):
    if not pregunta.strip() or k < 1:
        raise ValueError("Revisa la pregunta y la cantidad de fuentes.")
    if not coleccion.count():
        raise ValueError("Primero ejecuta python indice.py")
    vector = representar(pregunta, "RETRIEVAL_QUERY")
    datos = coleccion.query(query_embeddings=[vector], n_results=min(k, coleccion.count()))
    return [{"id": codigo, "fuente": meta["fuente"], "texto": texto}
            for codigo, meta, texto in zip(datos["ids"][0], datos["metadatas"][0], datos["documents"][0])]


def consultar(coleccion, pregunta, k=1, ruta="consultas.log"):
    trace_id = uuid4().hex
    registrar(trace_id, "inicio", ruta)
    try:
        return procesar(coleccion, validar(pregunta), k, ruta, trace_id)
    except Exception:
        registrar(trace_id, "error", ruta)
        raise


def procesar(coleccion, pregunta, k, ruta, trace_id):
    inicio = perf_counter()
    documentos = recuperar(coleccion, pregunta, k)
    medio = perf_counter()
    registrar(trace_id, "busqueda", ruta, segundos=medio-inicio, fragmentos=len(documentos))
    for documento in documentos:
        validar(documento["texto"])
    reglas = REGLAS
    cuerpo = armar_peticion(json.dumps({"pregunta": pregunta, "manual": documentos}, ensure_ascii=False), reglas)
    datos = con_reintento(lambda: enviar_peticion(cuerpo))
    texto = extraer_texto(datos)
    fuentes = [d["fuente"] for d in documentos]
    citas = set(re.findall(r"\[([^\]]+)\]", texto))
    if not citas or not citas.issubset(fuentes) or re.search(r"AIza|@|API_KEY", texto, re.I):
        texto = "Sin información verificable."
    uso = datos.get("usageMetadata") or {}
    costo = None
    if "promptTokenCount" in uso and "candidatesTokenCount" in uso:
        costo = calcular_costo(datos, 0.25 / 1_000_000, 1.50 / 1_000_000)
    registrar(trace_id, "respuesta", ruta, segundos=perf_counter()-medio, costo_usd=costo)
    return {"trace_id": trace_id, "respuesta": texto, "fuentes": fuentes, "k": k,
            "busqueda_s": round(medio - inicio, 3),
            "generacion_s": round(perf_counter() - medio, 3),
            "costo_generacion_usd": costo}


if __name__ == "__main__":
    print(consultar(abrir_indice(), input("Pregunta: ")))
