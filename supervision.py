from typing import TypedDict
from uuid import uuid4

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import StateGraph, START, END
from langgraph.types import Command, interrupt


class Solicitud(TypedDict):
    accion: str
    estado: str


def revisar(datos):
    decision = interrupt({"accion": datos["accion"], "pregunta": "¿Autorizas la revisión?"})
    return {"estado": "autorizada" if decision is True else "rechazada"}


def crear_flujo():
    grafo = StateGraph(Solicitud)
    grafo.add_node("revisar", revisar)
    grafo.add_edge(START, "revisar")
    grafo.add_edge("revisar", END)
    return grafo.compile(checkpointer=InMemorySaver())


def iniciar(accion):
    flujo = crear_flujo()
    config = {"configurable": {"thread_id": uuid4().hex}}
    pausa = flujo.invoke({"accion": accion, "estado": "pendiente"}, config)
    return flujo, config, pausa


if __name__ == "__main__":
    flujo, config, pausa = iniciar("Revisar solicitud de cambio")
    print(pausa["__interrupt__"][0].value)
    permiso = input("Escribe SI para autorizar la revisión: ").strip() == "SI"
    print(flujo.invoke(Command(resume=permiso), config)["estado"])
