from pathlib import Path
from ficha_datos import FICHA, CRITERIOS, REQUISITOS, HORAS
from verificar_ficha import comprobar

if __name__ == "__main__":
    plan = FICHA.split("## 5.")[-1]
    assert comprobar() and set(CRITERIOS.values()) == REQUISITOS
    assert all(c in plan for c in CRITERIOS)
    assert sum(HORAS) + 4 <= 18
    print("Cobertura y horas correctas.")
    ruta = Path("docs/revision_alcance.md")
    if not ruta.exists() or ruta.read_text(encoding="utf8").count("Hallazgo ") < 2:
        raise SystemExit("Falta documentar dos hallazgos de revisión con sus decisiones.")
