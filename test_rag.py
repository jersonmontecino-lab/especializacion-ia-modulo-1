from unittest.mock import Mock, patch

import pytest
from indice import indexar
from servicio_rag import consultar, recuperar


def test_indice_sin_documentos():
    coleccion = Mock()
    coleccion.count.return_value = 0
    with pytest.raises(ValueError):
        recuperar(coleccion, "despacho")


def test_limite_invalido():
    with pytest.raises(ValueError):
        recuperar(Mock(), "envío", 0)


def test_no_repite_vectores(tmp_path):
    coleccion = Mock()
    coleccion.get.return_value = {"ids": [], "metadatas": []}
    archivo = tmp_path / "envio.txt"
    archivo.write_text("3 días", encoding="utf8")
    with patch("indice.representar", return_value=[0.1]) as representar:
        assert indexar(coleccion, tmp_path) == (1, 0)
        guardado = coleccion.upsert.call_args.kwargs
        coleccion.get.return_value = guardado
        assert indexar(coleccion, tmp_path) == (0, 0)
        representar.assert_called_once()
        archivo.write_text("4 días", encoding="utf8")
        assert indexar(coleccion, tmp_path) == (1, 0)


def test_rechaza_fuente_inexistente():
    datos = {"candidates": [{"content": {"parts": [{"text": "4 días [otro.txt]" }]}}]}
    with patch("servicio_rag.recuperar", return_value=[{"fuente": "envio.txt", "texto": "3 días"}]), \
         patch("servicio_rag.enviar_peticion", return_value=datos):
        assert consultar(Mock(), "plazo")["respuesta"] == "Sin información verificable."
