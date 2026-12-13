from rubrica_gate3 import CRITERIOS, UMBRAL
from verificar_gate3 import comprobar
import sys


def test_pesos():
    assert sum(CRITERIOS.values()) == 100 and UMBRAL == 60


def test_error_detectado():
    assert not comprobar("control", [sys.executable, "-c", "raise SystemExit(1)"])[0]
