from verificar_decisiones import revisar
from servicio.logica import responder


def test_decisiones_y_limites():
    assert all(revisar()[:6])


def test_pedido_ficticio_sin_autenticacion():
    assert responder("PED-1001")["respuesta"] == "en tránsito"
