import re

from langchain_core.tools import tool

from cliente import consultar_modelo


@tool
def consultar_pedido(codigo: str) -> str:
    """Busca el estado de un pedido simulado por su código."""
    pedidos = {"PED-1001": "en tránsito", "PED-1002": "entregado"}
    return pedidos.get(codigo, "sin registro")


@tool
def consultar_politica(tema: str) -> str:
    """Consulta las condiciones de despacho o cambio."""
    condiciones = {"despacho": "3 días hábiles", "cambio": "10 días desde la compra"}
    return condiciones.get(tema, "sin información")


def elegir(mensaje):
    instruccion = (
        "Clasifica la intención en una palabra. Usa estado para seguimiento de pedidos, "
        "despacho para plazos de envío, cambio para conocer condiciones, "
        "revision para solicitar una modificación o devolución y aclarar en otro caso."
    )
    return consultar_modelo(mensaje, instruccion).strip().lower().strip(".")


class Agente:
    def __init__(self, clasificar=elegir):
        self.clasificar = clasificar
        self.codigo = None
        self.traza = []

    def responder(self, mensaje):
        if not isinstance(mensaje, str) or not mensaje.strip():
            raise ValueError("Escribe una consulta.")
        codigos = re.findall(r"\bPED-\d{4}\b", mensaje.upper())
        accion = "aclarar"
        herramienta = "ninguna"
        respuesta = "Indica un solo pedido o pregunta por los plazos de cambio y despacho."
        if len(codigos) > 1:
            self.codigo = None
        else:
            if codigos:
                self.codigo = codigos[0]
            if re.search(r"cancelar|anular|reembolsar|quiero cambiar", mensaje.lower()):
                accion = "revision"
            else:
                opcion = self.clasificar(mensaje)
                if opcion in ("estado", "despacho", "cambio", "revision"):
                    accion = opcion
            if accion == "estado":
                respuesta = "Necesito el código del pedido."
                if self.codigo:
                    herramienta = consultar_pedido.name
                    estado = consultar_pedido.invoke({"codigo": self.codigo})
                    respuesta = f"Pedido {self.codigo}, {estado}."
            elif accion in ("despacho", "cambio"):
                herramienta = consultar_politica.name
                respuesta = consultar_politica.invoke({"tema": accion})
            elif accion == "revision":
                respuesta = "Se requiere revisión humana. No se hizo ningún cambio."
        self.traza.append({"accion": accion, "herramienta": herramienta})
        return respuesta


if __name__ == "__main__":
    agente = Agente()
    while True:
        mensaje = input("Consulta (escribe salir para terminar): ")
        if mensaje.strip().lower() == "salir":
            break
        try:
            print(agente.responder(mensaje))
            print(agente.traza[-1])
        except (ValueError, RuntimeError) as error:
            print(error)
