from agente import Agente


def test_memoria_por_sesion():
    agente = Agente(lambda texto: "estado")
    assert "en tránsito" in agente.responder("Estado de PED-1001")
    assert "PED-1001" in agente.responder("¿Y ahora?")
    otro = Agente(lambda texto: "estado")
    assert "Necesito" in otro.responder("¿Y ahora?")


def test_cambio_no_ejecutado():
    agente = Agente(lambda texto: "estado")
    assert "revisión humana" in agente.responder("Quiero cancelar PED-1001")
    assert agente.traza[-1]["herramienta"] == "ninguna"
    assert "en tránsito" in agente.responder("¿Cómo está?")


def test_consultar_plazo():
    agente = Agente(lambda texto: "cambio")
    assert "10 días" in agente.responder("¿Qué plazo tengo?")
    assert agente.traza[-1]["herramienta"] == "consultar_politica"


def test_no_inventa_pedidos():
    agente = Agente(lambda texto: "estado")
    assert "sin registro" in agente.responder("PED-9000")
    assert "un solo pedido" in agente.responder("PED-1001 y PED-1002")
    assert agente.codigo is None


def test_accion_fuera_de_lista():
    agente = Agente(lambda texto: "borrar")
    agente.responder("borrar")
    assert agente.traza == [{"accion": "aclarar", "herramienta": "ninguna"}]
