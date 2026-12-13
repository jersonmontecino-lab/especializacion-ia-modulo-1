from typing import TypedDict
from uuid import uuid4

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import StateGraph, START, END
from langgraph.types import Command, interrupt

from registro_prompts import cargar


class Estado(TypedDict):
    activa: int
    propuesta: dict
    resultado: str


def revisar(estado):
    permiso = interrupt(estado["propuesta"])
    if permiso is True:
        return {"activa": estado["propuesta"]["version"], "resultado": "aprobada"}
    return {"resultado": "rechazada"}


def iniciar():
    grafo = StateGraph(Estado)
    grafo.add_node("revisar", revisar)
    grafo.add_edge(START, "revisar")
    grafo.add_edge("revisar", END)
    flujo = grafo.compile(checkpointer=InMemorySaver())
    config = {"configurable": {"thread_id": uuid4().hex}}
    propuesta = cargar().ultima("soporte")
    pausa = flujo.invoke({"activa": 1, "propuesta": propuesta, "resultado": "pendiente"}, config)
    return flujo, config, pausa


if __name__ == "__main__":
    flujo, config, pausa = iniciar()
    print("Propuesta para la sesión local", pausa["__interrupt__"][0].value)
    permiso = input("Escribe SI para aplicar la propuesta: ").strip() == "SI"
    estado = flujo.invoke(Command(resume=permiso), config)
    print(estado["resultado"], "Versión activa en esta sesión", estado["activa"])
