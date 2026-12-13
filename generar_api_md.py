import json
import os
import sys
from pathlib import Path
from unittest.mock import patch

from fastapi.testclient import TestClient
from servicio.main import app


def generar():
    rutas = app.openapi()["paths"]
    lineas = ["# API de soporte", "", "Dirección local `http://127.0.0.1:8000`. Abre `/docs` para probar las operaciones.", "",
              "Estos ejemplos usan el modo local. Cada consulta recibe un identificador distinto, que se omite en los ejemplos para poder repetir la comparación.", ""]
    with patch.dict(os.environ, {"MODO": "local"}), TestClient(app) as cliente:
        for ruta, metodos in rutas.items():
            for metodo, operacion in metodos.items():
                lineas.extend([f"## {metodo.upper()} {ruta}", "", "Estados documentados " + ", ".join(operacion["responses"]), ""])
                ejemplos = [None]
                if ruta == "/consultas":
                    ejemplos = [{"pregunta": "envío"}, {"pregunta": " "}]
                if "{codigo}" in ruta:
                    ejemplos = ["PED-1001", "PED-9999", "123"]
                for ejemplo in ejemplos:
                    url = ruta.replace("{codigo}", str(ejemplo))
                    if metodo == "post":
                        r = cliente.post(url, json=ejemplo)
                        lineas.append(f"Entrada `{json.dumps(ejemplo, ensure_ascii=False)}`")
                    else:
                        r = cliente.get(url)
                        lineas.append(f"Consulta `{url}`")
                    datos = r.json()
                    datos.pop("trace_id", None)
                    lineas.extend(["", f"HTTP {r.status_code}", "", "```json", json.dumps(datos, ensure_ascii=False, indent=2), "```", ""])
    return "\n".join(lineas)


if __name__ == "__main__":
    ruta = Path("docs/api.md")
    contenido = generar()
    if "--comprobar" in sys.argv:
        if ruta.read_text(encoding="utf8") != contenido:
            raise SystemExit("Los ejemplos de la API cambiaron.")
    else:
        ruta.write_text(contenido, encoding="utf8")
