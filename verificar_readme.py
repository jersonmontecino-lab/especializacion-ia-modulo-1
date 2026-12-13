import re
from pathlib import Path

if __name__ == "__main__":
    guia = Path("README.md").read_text(encoding="utf8")
    enlaces = re.findall(r"\]\(([^)]+)\)", guia)
    faltan = [e for e in enlaces if not e.startswith(("http", "#")) and not Path(e.split("#")[0]).exists()]
    if faltan:
        raise SystemExit("Rutas pendientes " + str(faltan))
    print("Los enlaces locales del README tienen destino.")
