from pathlib import Path
import re
from ensayo_demo import CASOS


def test_pasos_y_tiempo_estimado():
    guion = Path("docs/defensa.md").read_text(encoding="utf8")
    assert re.findall(r"^\d+\. ([^.]+)\.", guion, re.M) == [f[0] for f in CASOS[:7]]
    assert len(guion.split()) / 2 + 120 <= 480
