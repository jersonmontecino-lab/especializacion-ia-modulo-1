import argparse
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

from rubrica_gate3 import CRITERIOS, UMBRAL


def comprobar(nombre, comando):
    try:
        r = subprocess.run(comando, capture_output=True, text=True, errors="replace", timeout=600)
    except (OSError, subprocess.TimeoutExpired):
        return False, "No se pudo ejecutar."
    lineas = (r.stdout + r.stderr).strip().splitlines()
    resumen = lineas[-1] if lineas else "Sin mensajes de error"
    resumen = resumen.replace(" passed", " pruebas superadas").replace(", 1 warning in ", ", una advertencia en ").replace(" in ", " en ")
    if nombre == "Inicio" and r.returncode == 0:
        resumen = "Los servicios arrancaron y pasaron los controles de salud."
    if nombre == "Riesgos" and r.returncode == 0:
        resumen = "Pasaron las seis comprobaciones."
    if nombre == "Servicios":
        activos = set(r.stdout.split())
        return r.returncode == 0 and {"api", "interfaz"} <= activos, ", ".join(sorted(activos))
    return r.returncode == 0, resumen[:180]


def verificar(docker):
    python = sys.executable
    comandos = {
        "Pruebas": [python, "-m", "pytest", "-q"],
        "Pruebas parciales": [python, "-m", "pytest", "tests/parciales", "-q"],
        "Ejemplos de API": [python, "generar_api_md.py", "--comprobar"],
        "Guion": [python, "medir_guion.py"],
        "Respaldo": [python, "ensayo_demo.py", "--comprobar"],
        "Configuración": ["docker", "compose", "config", "--quiet"],
        "Matriz": [python, "verificar_matriz.py"],
        "Riesgos": [python, "verificar_riesgos.py"],
        "Enlaces": [python, "verificar_readme.py"],
        "Credenciales": [python, "buscar_secretos.py"],
        "Ficha": [python, "verificar_ficha_completa.py"],
        "Transferencia": [python, "verificar_decisiones.py"],
        "Composición": [python, "verificar_stack.py"],
        "Registro": [python, "verificar_registro.py"],
    }
    resultados = {n: comprobar(n, cmd) for n, cmd in comandos.items()}
    if docker:
        inicio = comprobar("Inicio", ["docker", "compose", "up", "-d", "--build", "--wait"])
        resultados["Inicio"] = inicio
        if inicio[0]:
            resultados["Servicios"] = comprobar("Servicios", ["docker", "compose", "ps", "--services", "--status", "running"])
            resultados["Instalación cruzada"] = comprobar("Instalación cruzada", [python, "verificar_entrega.py"])
            resultados["Interfaz"] = comprobar("Interfaz", [python, "registrar_ejecucion.py"])
            resultados["Registro final"] = comprobar("Registro final", [python, "verificar_registro.py"])
    return resultados


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--con-docker", action="store_true")
    parser.add_argument("--escribir", action="store_true")
    opciones = parser.parse_args()
    resultados = verificar(opciones.con_docker)
    valido = all(valor[0] for valor in resultados.values())
    estado = "Pruebas técnicas superadas" if valido and opciones.con_docker else "Provisional" if valido else "Pendiente de revisión"
    informe = ["# Gate 3 · Asistente de soporte", "", estado, "", datetime.now(timezone.utc).isoformat(), "",
               "## Verificación", ""]
    for nombre, (ok, detalle) in resultados.items():
        informe.append(f"- {"PASA" if ok else "REVISAR"} · {nombre}. {detalle}")
    informe += ["", "## Condiciones indispensables", ""]
    for nombre, controles in [
        ("NC-1. Ejecución en Docker", ["Inicio", "Servicios", "Interfaz", "Registro final"]),
        ("NC-2. API validada", ["Pruebas", "Ejemplos de API"]),
        ("NC-4. Patrones de credenciales", ["Credenciales"]),
    ]:
        cumple = all(resultados.get(c, (False,))[0] for c in controles)
        informe.append(f"- {nombre}. " + ("Comprobado." if cumple else "Por verificar."))
    informe += ["- NC-3. Demostración en vivo pendiente ante el evaluador.",
                "El corpus es ficticio. La búsqueda automática de credenciales solo cubre los patrones definidos.",
                "", "## Entregables", "",
                "[Código](../servicio/main.py) · [Composición](../compose.yaml) · [Guía](../README.md) · [Pruebas](matriz_pruebas.md) · [Riesgos](matriz_riesgos.md) · [Presentación](presentacion.pptx)",
                "", "## Pendientes de revisión", "",
                "El alcance necesita dos hallazgos y sus decisiones. La instalación necesita una revisión independiente o diferida. La transferencia requiere observar a otra persona siguiendo la guía. La demostración automática no sustituye la defensa cronometrada.",
                "", "## Pauta de evaluación", ""]
    for nombre, peso in CRITERIOS.items():
        informe.append(f"- {nombre} ({peso} puntos)")
    informe += ["", f"Umbral de la pauta {UMBRAL} de {sum(CRITERIOS.values())} puntos.",
                "La verificación técnica no asigna una nota ni acredita la defensa oral.",
                "La integración con Gemini se documentó por separado. La demostración con Docker utiliza el modo local.",
                "", "[Guion](defensa.md) · [Ensayo](demo_respaldo.md) · [Pruebas](calidad.md) · [Evidencia de Docker](ejecucion_externa.json)"]
    print("\n".join(informe))
    if opciones.escribir:
        Path("docs/gate3.md").write_text("\n".join(informe) + "\n", encoding="utf8")
    sys.exit(1 if not valido else 0 if opciones.con_docker else 2)
