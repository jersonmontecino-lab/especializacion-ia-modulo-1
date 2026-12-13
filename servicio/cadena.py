import re


def fundamentada(texto, documentos):
    citas = set(re.findall(r"\[([^\]]+)\]", texto))
    fuentes = {d["fuente"]: d["texto"].lower() for d in documentos}
    if not citas or not citas.issubset(fuentes):
        return False
    contexto = " ".join(fuentes[c] for c in citas)
    frase = re.sub(r"\[[^\]]+\]", "", texto.lower())
    if re.search(r"aiza|@|api_key", frase):
        return False
    for numero in re.findall(r"\b\d+\b", frase):
        if numero not in re.findall(r"\b\d+\b", contexto):
            return False
    return all(p not in frase or p in contexto for p in ("gratis", "gratuito", "garantizado"))
