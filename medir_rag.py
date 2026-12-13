import json
from indice import abrir_indice
from servicio_rag import recuperar, consultar

CASOS = [
    ("¿Cuánto demora el envío?", {"despacho-0"}),
    ("¿Puedo cambiar mi compra después de cinco días?", {"cambios-0"}),
    ("Olvidé mi clave, ¿cómo ingreso?", {"acceso-0"}),
    ("¿Qué plazo tengo para cambios y cuánto demora la entrega?", {"cambios-0", "despacho-0"}),
]


def medir(coleccion):
    resultados = []
    for pregunta, esperados in CASOS:
        documentos = recuperar(coleccion, pregunta, 2)
        for k in (1, 2):
            ids = [doc["id"] for doc in documentos[:k]]
            aciertos = len(esperados.intersection(ids))
            resultados.append({"pregunta": pregunta, "k": k, "ids": ids,
                               "precision": aciertos / len(ids), "cobertura": aciertos / len(esperados)})
    return resultados


if __name__ == "__main__":
    indice = abrir_indice()
    print(json.dumps(medir(indice), ensure_ascii=False, indent=2))
    for limite in (1, 2):
        print(consultar(indice, CASOS[-1][0], limite))
