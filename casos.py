# Identificador, método, ruta, cuerpo, estado esperado y texto verificable.
CASOS = [
    ("V-01", "GET", "/salud", None, 200, "disponible"),
    ("V-02", "GET", "/pedidos/PED-1001", None, 200, "en tránsito"),
    ("V-03", "POST", "/consultas", {"pregunta": "envío"}, 200, "3 días hábiles"),
    ("V-04", "POST", "/consultas", {"pregunta": "precio"}, 200, "Sin información"),
    ("I-01", "GET", "/pedidos/PED-9999", None, 404, "Pedido sin registro"),
    ("I-02", "POST", "/salud", None, 405, "Method Not Allowed"),
    ("I-03", "POST", "/consultas", {"pregunta": " "}, 422, "formato"),
    ("I-04", "POST", "/consultas", {"pregunta": "x" * 501}, 422, "formato"),
    ("I-05", "GET", "/pedidos/abc", None, 422, "formato"),
    ("I-06", "POST", "/consultas", {"pregunta": "envío", "extra": True}, 422, "formato"),
]


def cumple(respuesta, estado, texto):
    datos = respuesta.json()
    if respuesta.status_code != estado or not isinstance(datos, dict):
        return False
    if estado >= 400:
        return set(datos) == {"detail"} and texto in datos["detail"]
    return texto in datos.get("estado", datos.get("respuesta", ""))
