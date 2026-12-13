from pathlib import Path
import re

FICHA = Path("docs/ficha_diseno_funcional.md").read_text(encoding="utf8")
REQUISITOS = set(re.findall(r"^- (RN?F-\d+):", FICHA, re.M))
CRITERIOS = dict(re.findall(r"^- (CA-\d+) \((RN?F-\d+)\)", FICHA, re.M))
HORAS = [int(n) for n in re.findall(r"^- H\d+ \((\d+) h\)", FICHA, re.M)]
