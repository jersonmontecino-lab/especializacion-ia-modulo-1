from unittest.mock import Mock, patch

import pytest
import requests

import cliente


@pytest.fixture(autouse=True)
def preparar_prueba(monkeypatch):
    monkeypatch.setitem(cliente.headers, "x-goog-api-key", "clave_de_prueba")
    monkeypatch.setattr(cliente, "costo_total_sesion", 0.0)


@pytest.mark.parametrize("estado", [401, 403])
def test_credencial_rechazada(estado):
    with patch("cliente.requests.post", return_value=Mock(status_code=estado)):
        with pytest.raises(ValueError):
            cliente.enviar_peticion({})


@pytest.mark.parametrize("estado", [429, 500, 503])
def test_error_temporal_del_proveedor(estado):
    with patch("cliente.requests.post", return_value=Mock(status_code=estado)):
        with pytest.raises(TimeoutError):
            cliente.enviar_peticion({})


@pytest.mark.parametrize("error", [requests.Timeout(), requests.ConnectionError()])
def test_falla_de_red(error):
    with patch("cliente.requests.post", side_effect=error):
        with pytest.raises(TimeoutError):
            cliente.enviar_peticion({})


def test_respuesta_correcta():
    respuesta = Mock(status_code=200)
    respuesta.json.return_value = {"dato": 12}
    with patch("cliente.requests.post", return_value=respuesta) as enviar:
        assert cliente.enviar_peticion({"a": 1}) == {"dato": 12}
        enviar.assert_called_once_with(cliente.URL, json={"a": 1}, headers=cliente.headers, timeout=10)


def test_error_permanente_no_se_repite():
    funcion = Mock(side_effect=ValueError("clave"))
    with patch("cliente.time.sleep") as pausa, pytest.raises(ValueError):
        cliente.con_reintento(funcion)
    pausa.assert_not_called()
    funcion.assert_called_once()


def test_recupera_al_segundo_intento():
    funcion = Mock(side_effect=[TimeoutError(), "listo"])
    with patch("cliente.time.sleep") as pausa:
        assert cliente.con_reintento(funcion) == "listo"
    pausa.assert_called_once()
    assert funcion.call_count == 2


def test_agota_tres_intentos_sin_espera_final():
    funcion = Mock(side_effect=TimeoutError)
    with patch("cliente.time.sleep") as pausa, pytest.raises(TimeoutError):
        cliente.con_reintento(funcion)
    assert funcion.call_count == 3
    assert pausa.call_count == 2
    assert pausa.call_args_list[0].args[0] < pausa.call_args_list[1].args[0]


def test_costo_sin_datos():
    assert cliente.registrar_costo({}) == 0


def test_costo_acumulado():
    for _ in range(2):
        assert cliente.registrar_costo({"usageMetadata": {"totalTokenCount": 1000}}) == cliente.COSTO_POR_1000_TOKENS
    assert cliente.costo_total_sesion == 2 * cliente.COSTO_POR_1000_TOKENS


def test_costo_con_desglose():
    uso = {"promptTokenCount": 100, "candidatesTokenCount": 20, "thoughtsTokenCount": 30}
    assert cliente.registrar_costo({"usageMetadata": uso}) == pytest.approx(0.0001)


def test_consulta_sin_reintentos():
    datos = {"candidates": [{"content": {"parts": [{"text": "Hola"}]}}],
             "usageMetadata": {"totalTokenCount": 1000}}
    with patch("cliente.enviar_peticion", return_value=datos) as enviar, patch("cliente.time.sleep") as pausa:
        assert cliente.consultar_modelo("Saluda") == "Hola"
    enviar.assert_called_once()
    pausa.assert_not_called()
    assert cliente.costo_total_sesion == cliente.COSTO_POR_1000_TOKENS


def test_consulta_agotada():
    with patch("cliente.con_reintento", side_effect=TimeoutError), pytest.raises(RuntimeError):
        cliente.consultar_modelo("Hola")
    assert cliente.costo_total_sesion == 0


def test_pregunta_vacia_no_llama_al_proveedor():
    with patch("cliente.requests.post") as enviar, pytest.raises(ValueError):
        cliente.consultar_modelo(" ")
    enviar.assert_not_called()
