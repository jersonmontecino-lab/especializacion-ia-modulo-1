from ensayo_demo import CASOS
from fastapi.testclient import TestClient
from servicio.main import app


def test_ensayo(monkeypatch):
    monkeypatch.setenv("MODO", "local")
    with TestClient(app) as cliente:
        for titulo, ruta, pregunta, estado, texto in CASOS:
            r = cliente.get(ruta) if pregunta is None else cliente.post(ruta, json={"pregunta": pregunta})
            assert r.status_code == estado and texto in r.text, titulo
