import re
from pathlib import Path
from ensayo_demo import CASOS

guion = Path("docs/defensa.md").read_text(encoding="utf8")
pasos = re.findall(r"^\d+\. ([^.]+)\.", guion, re.M)
if pasos != [caso[0] for caso in CASOS[:7]]:
    raise SystemExit("Los siete pasos no coinciden con la demostración.")
for paso in pasos:
    print(paso)
segundos = len(guion.split()) / 2 + 120
print(f"Tiempo estimado con dos minutos de demostración: {segundos:.0f} segundos.")
if segundos > 480:
    raise SystemExit("Revisar duración de la defensa.")
