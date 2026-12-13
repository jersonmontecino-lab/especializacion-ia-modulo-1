import json
from pathlib import Path
from statistics import mean

from pipeline import metricas, tokenizar, vectorizar


def evaluar(casos):
    resultados = []
    for caso in casos:
        salida = caso["respuesta"]
        referencia = caso["referencia"]
        palabras = tokenizar(salida)
        esperadas = tokenizar(referencia)
        vocabulario = sorted(set(palabras + esperadas))
        precision, cobertura, f1 = metricas(salida, referencia)
        resultados.append({
            **caso,
            "vocabulario": vocabulario,
            "vector_salida": vectorizar(palabras, vocabulario),
            "vector_referencia": vectorizar(esperadas, vocabulario),
            "precision": precision,
            "cobertura": cobertura,
            "f1": f1
        })
    return resultados


if __name__ == "__main__":
    raiz = Path(__file__).resolve().parent
    casos = json.loads((raiz / "salidas.json").read_text(encoding="utf8"))
    resultados = evaluar(casos)
    for numero, caso in enumerate(resultados, start=1):
        print(numero, caso["respuesta"])
        print(f"Precisión {caso['precision']:.3f} | Cobertura {caso['cobertura']:.3f} | F1 {caso['f1']:.3f}")
    print("F1 promedio", round(mean(caso["f1"] for caso in resultados), 3))
    (raiz / "resultados.json").write_text(
        json.dumps(resultados, ensure_ascii=False, indent=2), encoding="utf8"
    )
