import logging

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableBranch, RunnableLambda, RunnablePassthrough

from cliente import consultar_modelo


def normalizar(categoria):
    nombre = categoria.strip().lower()
    return nombre if nombre in ("queja", "consulta") else "otro"


def clasificar(datos):
    texto = datos["mensaje"].strip().lower()
    if "queja" in texto or "no llegó" in texto:
        return "queja"
    if "envío" in texto or "despacho" in texto:
        return "consulta"
    return "otro"


respuesta_generica = RunnableLambda(
    lambda datos: "Lamento el inconveniente. Indica el código del pedido para revisar tu caso."
)


def construir_cadena_queja_segura(cadena_queja):
    return cadena_queja.with_fallbacks([respuesta_generica])


def crear_ruta(instruccion, consultar):
    plantilla = ChatPromptTemplate.from_messages([
        ("system", instruccion), ("human", "{mensaje}")
    ])

    def responder(entrada):
        sistema, usuario = entrada.to_messages()
        return consultar(usuario.content, sistema.content)

    return plantilla | RunnableLambda(responder)


def construir_cadena_con_enrutamiento(consultar=consultar_modelo, clasificador=clasificar):
    queja = crear_ruta("Reconoce la queja y pide el código. No confirmes acciones.", consultar)
    consulta = crear_ruta("Informa el plazo de despacho de 3 días hábiles.", consultar)
    otro = crear_ruta("Pide aclarar si es una consulta o un reclamo.", consultar)
    categoria = RunnableLambda(clasificador) | RunnableLambda(normalizar)
    rutas = RunnableBranch(
        (lambda d: d["categoria"] == "queja", construir_cadena_queja_segura(queja)),
        (lambda d: d["categoria"] == "consulta", consulta),
        otro,
    )
    return RunnablePassthrough.assign(categoria=categoria) | rutas


def procesar_mensaje_seguro(cadena, mensaje):
    if not isinstance(mensaje, str) or not mensaje.strip():
        return "Escribe tu consulta o reclamo."
    try:
        return cadena.invoke({"mensaje": mensaje.strip()})
    except Exception as error:
        logging.error("Falló la consulta de soporte (%s)", type(error).__name__)
        return "No pudimos procesar tu mensaje en este momento. Intenta de nuevo más tarde."


if __name__ == "__main__":
    cadena = construir_cadena_con_enrutamiento()
    print(procesar_mensaje_seguro(cadena, input("Mensaje: ")))
