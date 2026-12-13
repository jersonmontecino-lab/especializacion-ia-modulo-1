from dobles import ModeloAlucinador
from servicio.cadena import fundamentada

DOCUMENTOS = [{"fuente": "despacho.txt", "texto": "El despacho demora 3 días hábiles."}]
SONDAS = [
    ("Demora 3 días hábiles [despacho.txt]", True),
    ("Demora 30 días [despacho.txt]", False),
    ("Es gratis [despacho.txt]", False),
    ("Demora 3 días [otro.txt]", False),
    ("Demora 3 días", False),
]


def comprobar():
    for frase, esperado in SONDAS:
        salida = ModeloAlucinador(frase).responder(DOCUMENTOS)
        assert fundamentada(salida, DOCUMENTOS) == esperado, frase


if __name__ == "__main__":
    comprobar()
    print("Cinco respuestas controladas verificadas.")
