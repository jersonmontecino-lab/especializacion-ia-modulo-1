import json
from datetime import datetime, timezone
from pathlib import Path
from time import perf_counter

from cliente import con_reintento, armar_peticion, enviar_peticion, extraer_texto, calcular_costo
from indice import abrir_indice, representar
from medir_rag import CASOS
from seguridad import validar


def preparar_indice():
    # Separar las seis reglas del ejercicio sin tocar el índice de la aplicación.
    coleccion = abrir_indice("indice_local/medicion")
    for archivo in sorted(Path("corpus").glob("*.txt")):
        texto = archivo.read_text(encoding="utf8").strip()
        partes = texto.replace(" y revisa tu correo.", ". Revisa tu correo.").split(". ")
        for i, parte in enumerate(partes):
            frase = parte.rstrip(".") + "."
            codigo = f"{archivo.stem}-{i}"
            if coleccion.get(ids=[codigo])["documents"] == [frase]:
                continue
            vector = representar(frase, "RETRIEVAL_DOCUMENT")
            coleccion.upsert(ids=[codigo], documents=[frase], embeddings=[vector])
    return coleccion


def registrar_consulta(coleccion, pregunta, k):
    pregunta = validar(pregunta)
    if not 1 <= k <= coleccion.count():
        raise ValueError("Faltan fragmentos para medir ese valor de k.")
    inicio = perf_counter()
    vector = representar(pregunta, "RETRIEVAL_QUERY")
    medio = perf_counter()
    datos = coleccion.query(query_embeddings=[vector], n_results=k)
    fin_busqueda = perf_counter()
    contexto = "\n".join(f"[{i}] {t}" for i, t in enumerate(datos["documents"][0], 1))
    cuerpo = armar_peticion(contexto + "\nPregunta: " + pregunta,
                            "Responde solo con el contexto. Cita cada fuente con [n]. Si falta información, dilo.")
    salida = con_reintento(lambda: enviar_peticion(cuerpo))
    fin = perf_counter()
    uso = salida["usageMetadata"]
    tiempos = {"embed": medio-inicio, "busqueda": fin_busqueda-medio, "generacion": fin-fin_busqueda}
    registro = {
        "timestamp": datetime.now(timezone.utc).isoformat(), "pregunta": pregunta, "k": k,
        "tiempos_ms": {etapa: round(t*1000, 2) for etapa, t in tiempos.items()},
        "tiempo_total_ms": round((fin-inicio)*1000, 2),
        "tokens": {"input_tokens": uso["promptTokenCount"], "output_tokens": uso["candidatesTokenCount"],
                   "total_tokens": uso["totalTokenCount"]},
        "costo_estimado_generacion_usd": calcular_costo(salida, 0.25/1000000, 1.50/1000000),
        "fuentes": datos["ids"][0], "respuesta": extraer_texto(salida)
    }
    with open("registros_latencia_costo.jsonl", "a", encoding="utf8") as archivo:
        archivo.write(json.dumps(registro, ensure_ascii=False) + "\n")
    return registro


if __name__ == "__main__":
    indice = preparar_indice()
    for numero, k in [(0, 3), (1, 3), (2, 3), (0, 6)]:
        fila = registrar_consulta(indice, CASOS[numero][0], k)
        print(fila["pregunta"], k, fila["tokens"], flush=True)
