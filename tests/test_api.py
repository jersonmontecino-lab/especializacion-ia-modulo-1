import pytest
from fastapi.testclient import TestClient

from casos import CASOS, cumple
from servicio.main import app


@pytest.mark.parametrize("codigo,metodo,ruta,cuerpo,estado,texto", CASOS, ids=[c[0] for c in CASOS])
def test_caso(monkeypatch, codigo, metodo, ruta, cuerpo, estado, texto):
    monkeypatch.setenv("MODO", "local")
    with TestClient(app) as cliente:
        respuesta = cliente.request(metodo, ruta, json=cuerpo)
        assert cumple(respuesta, estado, texto), codigo
