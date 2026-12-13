from pathlib import Path
import subprocess
import sys

if __name__ == "__main__":
    for archivo in ("verificar_stack.py", "buscar_secretos.py", "verificar_ejecucion.py"):
        subprocess.run([sys.executable, archivo], check=True)
    if not Path("docs/verificacion_cruzada.md").exists():
        raise SystemExit("Falta el registro de revisión de la unidad 3.3.")
