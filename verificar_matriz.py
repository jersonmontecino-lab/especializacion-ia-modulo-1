from pathlib import Path
from matriz_pruebas import ejecutar, informe


def reglas(filas):
    return [
        len(filas) >= 4,
        {f[1] for f in filas} >= {"válido", "inválido", "borde"},
        {f[0] for f in filas} >= {f"RF-0{i}" for i in range(1, 6)},
        all(f[3] == f[5] for f in filas),
        all(f[-1] == "PASA" for f in filas),
        Path("docs/matriz_pruebas.md").read_text(encoding="utf8") == informe(filas),
    ]


if __name__ == "__main__":
    resultados = reglas(ejecutar())
    print(sum(resultados), "de 6 controles de la matriz")
    raise SystemExit(int(not all(resultados)))
