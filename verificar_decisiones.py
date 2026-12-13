from pathlib import Path


def filas(ruta, prefijo):
    texto = Path(ruta).read_text(encoding="utf8")
    return [[c.strip() for c in l.strip("|").split("|")] for l in texto.splitlines() if l.startswith("| " + prefijo)]


def revisar():
    d = filas("docs/decisiones.md", "D-")
    l = filas("docs/limitaciones.md", "L-")
    guia = Path("README.md").read_text(encoding="utf8")
    return [
        len(d) >= 5 and all(len(f)==6 and all(f) for f in d),
        all(len(f[-1]) > 15 for f in d),
        all(f[0] in guia for f in d),
        len(l) >= 1 and all(len(f)==6 and all(f) for f in l),
        all(f[3].startswith("R-") and len(f[-1])>15 for f in l),
        all(f[0] in guia for f in l),
        Path("docs/transferencia.md").exists() and any("transferencia:" in f[2] for f in l),
    ]


if __name__ == "__main__":
    resultados = revisar()
    for i, ok in enumerate(resultados, 1):
        print(f"DEC-{i}", "PASA" if ok else "PENDIENTE")
    raise SystemExit(int(not all(resultados)))
