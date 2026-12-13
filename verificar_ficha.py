from pathlib import Path
from ficha_datos import FICHA, REQUISITOS


def comprobar():
    return (all(f"## {n}." in FICHA for n in range(1, 6))
            and len(REQUISITOS) >= 8 and Path("docs/diagrama_arquitectura.png").is_file())


if __name__ == "__main__":
    print("Ficha y diagrama", comprobar())
    raise SystemExit(int(not comprobar()))
