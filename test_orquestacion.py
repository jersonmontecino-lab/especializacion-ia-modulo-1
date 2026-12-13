from unittest.mock import MagicMock

import pytest

from enrutamiento import construir_cadena_con_enrutamiento, procesar_mensaje_seguro


@pytest.mark.parametrize("mensaje, esperado", [
    ("No llegó el pedido", "Reconoce la queja"),
    ("¿Cuánto tarda el ENVÍO?", "Informa el plazo"),
    ("Hola", "Pide aclarar"),
])
def test_rutas(mensaje, esperado):
    modelo = MagicMock(return_value="Respuesta de soporte")
    cadena = construir_cadena_con_enrutamiento(modelo)
    assert procesar_mensaje_seguro(cadena, mensaje) == "Respuesta de soporte"
    pregunta, instrucciones = modelo.call_args.args
    assert pregunta == mensaje
    assert esperado in instrucciones


def test_normalizacion():
    cadena = construir_cadena_con_enrutamiento(lambda p, s: s, lambda d: " QUEJA  ")
    assert "Reconoce la queja" in cadena.invoke({"mensaje": "Ayuda"})


def test_respaldo_queja():
    modelo = MagicMock(side_effect=TimeoutError())
    cadena = construir_cadena_con_enrutamiento(modelo)
    assert "Indica el código del pedido" in procesar_mensaje_seguro(cadena, "Queja")
    modelo.assert_called_once()


def test_error_de_clasificacion(caplog):
    def falla(datos):
        raise RuntimeError("dato privado")

    cadena = construir_cadena_con_enrutamiento(clasificador=falla)
    assert "Intenta de nuevo" in procesar_mensaje_seguro(cadena, "Hola")
    assert "RuntimeError" in caplog.text
    assert "dato privado" not in caplog.text


def test_vacio():
    assert procesar_mensaje_seguro(None, "  ") == "Escribe tu consulta o reclamo."
