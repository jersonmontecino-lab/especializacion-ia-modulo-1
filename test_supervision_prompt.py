from langgraph.types import Command
from grafo_supervision import iniciar
from registro_prompts import cargar
from matriz_riesgos import categoria_riesgo, esta_en_el_limite, riesgos


def test_versiones():
    registro = cargar()
    reciente = registro.ultima("soporte")
    assert reciente["version"] == 2
    assert reciente["huella"] != registro.versiones["soporte"][1]["huella"]


def test_ambas_decisiones():
    sesiones = set()
    for permiso, version in [(True, 2), (False, 1)]:
        flujo, config, pausa = iniciar()
        sesiones.add(config["configurable"]["thread_id"])
        assert pausa["__interrupt__"] and pausa["activa"] == 1
        final = flujo.invoke(Command(resume=permiso), config)
        assert final["activa"] == version
        assert final["resultado"] == ("aprobada" if permiso else "rechazada")
    assert len(sesiones) == 2


def test_matriz():
    assert len(riesgos) >= 5
    assert any(categoria_riesgo(p*i) == "ALTO" for _, p, i, _ in riesgos)
    assert esta_en_el_limite(3, 3)
    assert not esta_en_el_limite(5, 5)
