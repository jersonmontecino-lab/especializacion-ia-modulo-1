import requests
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableBranch, RunnableLambda, RunnablePassthrough

from cliente import consultar_modelo


def clasificar(datos):
    texto = datos["pregunta"].lower()
    if "cambiar producto" in texto or "cambiar mi pedido" in texto:
        return "cambio"
    if "despacho" in texto or "envío" in texto:
        return "despacho"
    return "aclarar"


def crear_cadena(consultar=consultar_modelo):
    plantilla = ChatPromptTemplate.from_messages([
        ("system", "Solo informa que el despacho demora 3 días hábiles. No confirmes pedidos."),
        ("human", "{pregunta}"),
    ])

    def consultar_despacho(mensaje):
        sistema, pregunta = mensaje.to_messages()
        return consultar(pregunta.content, sistema.content)

    def respaldo(datos):
        return "No pude consultar el servicio. El plazo general es de 3 días hábiles."

    despacho = plantilla | RunnableLambda(consultar_despacho) | StrOutputParser()
    despacho = despacho.with_fallbacks(
        [RunnableLambda(respaldo)],
        exceptions_to_handle=(RuntimeError, TimeoutError, requests.RequestException),
    )
    rutas = RunnableBranch(
        (lambda d: d["categoria"] == "despacho", despacho),
        (lambda d: d["categoria"] == "cambio",
         RunnableLambda(lambda d: "Un ejecutivo debe revisar el cambio. No se modificó el pedido.")),
        RunnableLambda(lambda d: "¿Quieres consultar un despacho o solicitar un cambio?"),
    )
    return RunnablePassthrough.assign(categoria=RunnableLambda(clasificar)) | RunnablePassthrough.assign(respuesta=rutas)


def ejecutar(pregunta, consultar=consultar_modelo):
    if not isinstance(pregunta, str) or not pregunta.strip():
        raise ValueError("Escribe una pregunta.")
    try:
        return crear_cadena(consultar).invoke({"pregunta": pregunta.strip()})
    except ValueError as error:
        raise RuntimeError("Revisa los datos y la configuración del cliente.") from error


if __name__ == "__main__":
    try:
        resultado = ejecutar(input("Escribe una pregunta: "))
        print(resultado["categoria"], resultado["respuesta"])
    except (ValueError, RuntimeError) as error:
        print(error)
