from pipeline import limpiar, tokenizar, vectorizar, metricas


def test_conserva_negacion_cifras_y_tildes():
    assert limpiar("  ¡NO llega en 3 DÍAS! ") == "no llega en 3 días"


def test_vector_con_orden_comun():
    assert vectorizar(tokenizar("hola hola"), ["adiós", "hola"]) == [0, 2]


def test_repetir_no_aumenta_la_cobertura():
    assert metricas("gato gato", "gato") == (0.5, 1, 2 / 3)


def test_sin_palabras():
    assert metricas("", "") == (0, 0, 0)
    assert metricas("hola", "") == (0, 0, 0)


def test_mismo_vocabulario_distinto_orden():
    assert metricas("Ana llama a José", "José llama a Ana") == (1, 1, 1)
