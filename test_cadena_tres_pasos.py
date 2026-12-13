from unittest.mock import MagicMock

from cadena_tres_pasos import construir_cadena


def test_conexion_entre_pasos():
    modelo = MagicMock(side_effect=["Necesita una fecha", "Borrador de envío", "Respuesta revisada"])
    cadena = construir_cadena(modelo)
    assert cadena.invoke({"mensaje": "¿Llega mañana?"}) == "Respuesta revisada"
    assert modelo.call_count == 3
    primero, segundo, tercero = modelo.call_args_list
    assert "¿Llega mañana?" in primero.args[0]
    assert "Necesita una fecha" in segundo.args[0]
    assert "Borrador de envío" in tercero.args[0]
