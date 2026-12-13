import re
from collections import Counter
from unicodedata import normalize


def limpiar(texto):
    texto = normalize("NFC", texto).lower()
    return " ".join(re.findall(r"[a-záéíóúüñ0-9]+", texto))


def tokenizar(texto):
    return limpiar(texto).split()


def vectorizar(tokens, vocabulario):
    conteo = Counter(tokens)
    return [conteo[palabra] for palabra in vocabulario]


def metricas(generado, referencia):
    salida = Counter(tokenizar(generado))
    esperada = Counter(tokenizar(referencia))
    aciertos = (salida & esperada).total()
    precision = aciertos / salida.total() if salida else 0
    cobertura = aciertos / esperada.total() if esperada else 0
    suma = precision + cobertura
    f1 = 2 * precision * cobertura / suma if suma else 0
    return precision, cobertura, f1
