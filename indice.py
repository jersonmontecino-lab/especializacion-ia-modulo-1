from pathlib import Path
from hashlib import sha256

import chromadb
import requests

from cliente import headers

RAIZ = Path(__file__).resolve().parent
MODELO = "gemini-embedding-001"


def representar(texto, tipo):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODELO}:embedContent"
    cuerpo = {"content": {"parts": [{"text": texto}]}, "taskType": tipo}
    respuesta = requests.post(url, headers=headers, json=cuerpo, timeout=(10, 45))
    respuesta.raise_for_status()
    return respuesta.json()["embedding"]["values"]


def abrir_indice(ruta=RAIZ / "indice_local"):
    cliente = chromadb.PersistentClient(path=str(ruta))
    return cliente.get_or_create_collection("manual_soporte", embedding_function=None,
                                            metadata={"hnsw:space": "cosine"})


def indexar(coleccion, carpeta=RAIZ / "corpus"):
    previos = coleccion.get(include=["metadatas"])
    huellas = dict(zip(previos["ids"], previos["metadatas"]))
    actuales = set()
    cambios = 0
    for archivo in sorted(carpeta.glob("*.txt")):
        for numero, bloque in enumerate(archivo.read_text(encoding="utf8").split("\n\n")):
            texto = bloque.strip()
            if not texto:
                continue
            codigo = f"{archivo.stem}-{numero}"
            actuales.add(codigo)
            huella = sha256((MODELO + texto).encode()).hexdigest()
            if huellas.get(codigo, {}).get("huella") == huella:
                continue
            vector = representar(texto, "RETRIEVAL_DOCUMENT")
            coleccion.upsert(ids=[codigo], embeddings=[vector], documents=[texto],
                             metadatas=[{"fuente": archivo.name, "huella": huella}])
            cambios += 1
    if not actuales:
        raise ValueError("No hay documentos para indexar.")
    antiguos = set(huellas) - actuales
    if antiguos:
        coleccion.delete(ids=list(antiguos))
    return cambios, len(antiguos)


if __name__ == "__main__":
    indice = abrir_indice()
    print("Actualizados y eliminados", indexar(indice))
    print("Fragmentos guardados", indice.count())
