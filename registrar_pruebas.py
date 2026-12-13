from datetime import datetime
from pathlib import Path

from cliente_externo import ejecutar


if __name__ == "__main__":
    base = "http://127.0.0.1:8000"
    filas = ejecutar(base)
    validos = [f for f in filas if f[0].startswith("V-") and f[3] == 200]
    invalidos = [f for f in filas if f[0].startswith("I-") and f[3] >= 400]
    if len(validos) < 3 or len(invalidos) < 5 or not {404, 405, 422} <= {f[3] for f in invalidos}:
        raise SystemExit("Falta cobertura en la tabla.")
    correcto = all(f[-1] == "PASA" for f in filas)
    informe = ["# Registro de pruebas HTTP", "", datetime.now().astimezone().isoformat(), "",
               f"Servicio de soporte en modo local en {base}", "",
               "Resultado general " + ("PASA" if correcto else "FALLA"), "",
               "| Caso | Método | Ruta | Esperado | Recibido | Resultado |",
               "|---|---|---|---:|---:|---|"]
    for fila in filas:
        informe.append("| " + " | ".join(map(str, fila)) + " |")
    Path("docs/registro_pruebas.md").write_text("\n".join(informe) + "\n", encoding="utf8")
    print(informe[6])
    raise SystemExit(int(not correcto))
