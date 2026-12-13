from pathlib import Path

# Riesgo, probabilidad e impacto iniciales, control, prueba, estado, valores residuales y revisión.
RIESGOS = [
    ("Plazo inventado", 4, 4, "Contrastar cifras y fuentes", "cifras", "parcial", 3, 4, "Soporte coteja la relación entre plazo y producto."),
    ("Cita inexistente", 3, 4, "Revisar el nombre de la fuente", "citas", "verificado", 1, 4, "Soporte lee la cita si hay dudas."),
    ("Instrucción indebida", 3, 4, "Validar la entrada", "entrada", "parcial", 2, 4, "Revisar expresiones nuevas que el filtro no reconoce."),
    ("Cancelación involuntaria", 2, 5, "Bloquear la escritura", "pedido", "verificado", 1, 5, "Un ejecutivo debe evaluar la solicitud."),
    ("Exposición de datos", 3, 4, "Excluir el contenido de los registros", "traza", "parcial", 2, 4, "Revisar nuevas integraciones antes de exportar."),
    ("Precio sin respaldo", 3, 3, "Reconocer que falta información", "precio", "verificado", 1, 3, "Consultar a ventas cuando falte la tarifa."),
    ("Consulta de pedido ajeno", 3, 5, "Limitar la demostración a pedidos ficticios", "identidad", "aceptado", 3, 5, "El responsable debe impedir el uso con clientes hasta validar identidad."),
]


def tabla():
    filas = ["# Matriz de riesgos", "", "Probabilidad e impacto se estiman de 1 a 5. El producto de ambos indica la prioridad.",
             "", "| ID | Riesgo | Inicial | Control | Evidencia | Estado | Residual | Revisión y límites |",
             "|---|---|---|---|---|---|---|---|"]
    for i, r in sorted(enumerate(RIESGOS, 1), key=lambda par: -par[1][6]*par[1][7]):
        titulo, p, impacto, control, prueba, estado, a, b, nota = r
        filas.append(f"| R-{i:02} | {titulo} | {p} × {impacto} | {control} | {prueba} | {estado} | {a} × {b} = {a*b} | {nota} |")
    return "\n".join(filas) + "\n"


if __name__ == "__main__":
    Path("docs/matriz_riesgos.md").write_text(tabla(), encoding="utf8")
