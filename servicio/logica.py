import re
import unicodedata
from pathlib import Path
from uuid import uuid4

from seguridad import validar

PEDIDOS = {"PED-1001": "en tránsito", "PED-1002": "entregado"}
MANUAL = Path(__file__).resolve().parents[1] / "corpus"


def responder(texto, modo="local"):
    pregunta = validar(texto)
    normal = unicodedata.normalize("NFKD", pregunta).encode("ascii", "ignore").decode().lower()
    salida = {"trace_id": uuid4().hex, "respuesta": "Sin información en el manual.", "fuentes": [], "modo": "local"}
    if re.search(r"cancelar|anular|reembolso|quiero cambiar", normal):
        salida["respuesta"] = "Se requiere revisión humana. No se modificó el pedido."
    elif "ped-" in normal:
        if len(re.findall("ped-", normal)) != 1:
            raise ValueError("Escribe un solo pedido.")
        codigo = re.search(r"\bped-\d{4}\b", normal)
        if not codigo:
            raise ValueError("Formato de pedido incorrecto.")
        salida["respuesta"] = PEDIDOS.get(codigo.group().upper(), "Pedido sin registro.")
    elif modo == "gemini":
        from servicio_rag import abrir_indice, consultar
        resultado = consultar(abrir_indice(), pregunta, k=2)
        salida.update(resultado)
        salida["modo"] = "gemini"
    else:
        temas = {"despacho": "despacho|envio|entrega", "cambios": "cambio|cambiar", "acceso": "clave|contrasena|acceso"}
        frases = []
        for tema, patron in temas.items():
            if re.search(patron, normal):
                archivo = MANUAL / f"{tema}.txt"
                frases.append(archivo.read_text(encoding="utf8").strip())
                salida["fuentes"].append(archivo.name)
        if frases:
            salida["respuesta"] = " ".join(frases)
    return salida
