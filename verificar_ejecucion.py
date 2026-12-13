import requests

from escenarios import CASOS


def comprobar():
    assert requests.get("http://127.0.0.1:8000/salud", timeout=5).json()["estado"] == "disponible"
    assert requests.get("http://127.0.0.1:8080/", timeout=5).status_code == 200
    for numero in (0, 4, 9):
        pregunta, estado, texto = CASOS[numero]
        r = requests.post("http://127.0.0.1:8080/consultas", json={"pregunta": pregunta}, timeout=10)
        assert r.status_code == estado and texto in r.text
    print("5 de 5 comprobaciones correctas")


if __name__ == "__main__":
    comprobar()
