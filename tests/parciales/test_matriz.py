from matriz_pruebas import ejecutar
from verificar_matriz import reglas


def test_matriz(monkeypatch):
    monkeypatch.setenv("MODO", "local")
    filas = ejecutar()
    assert all(reglas(filas))
    assert not all(reglas(filas[1:]))


def test_evidencia():
    from verificar_riesgos import evidencias
    assert all(evidencias().values())
