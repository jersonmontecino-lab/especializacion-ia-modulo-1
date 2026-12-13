from unittest.mock import Mock

import pytest

from cadena import ejecutar


def test_despacho():
    cliente = Mock(return_value="Son 3 días hábiles.")
    datos = ejecutar("¿Cuánto tarda el envío?", cliente)
    assert datos["respuesta"] == "Son 3 días hábiles."
    assert datos["categoria"] == "despacho"
    assert cliente.call_args.args[0] == datos["pregunta"]


def test_cambio_tiene_prioridad():
    cliente = Mock()
    datos = ejecutar("Quiero cambiar mi pedido antes del despacho", cliente)
    assert datos["categoria"] == "cambio"
    assert "No se modificó" in datos["respuesta"]
    cliente.assert_not_called()


def test_mensaje_ambiguo():
    assert ejecutar("Hola", Mock())["categoria"] == "aclarar"


def test_respaldo():
    cliente = Mock(side_effect=RuntimeError("Servicio caído"))
    assert "plazo general" in ejecutar("despacho", cliente)["respuesta"]
    cliente.assert_called_once()


def test_configuracion_invalida():
    with pytest.raises(RuntimeError, match="configuración"):
        ejecutar("despacho", Mock(side_effect=ValueError("Clave ausente")))


def test_entrada_vacia():
    with pytest.raises(ValueError):
        ejecutar(" ")
