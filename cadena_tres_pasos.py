from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableLambda

from cliente import consultar_modelo


def construir_cadena(consultar=consultar_modelo):
    # Identificar qué necesita la persona.
    resumir = PromptTemplate.from_template(
        "Resume la necesidad en una frase, conservando el código del pedido. Mensaje: {mensaje}"
    )
    # Preparar una respuesta según las reglas de soporte.
    redactar = PromptTemplate.from_template(
        "Redacta una respuesta para esta solicitud: {resumen}. "
        "El plazo general es de 3 días hábiles. No tienes acceso al estado real."
    )
    # Comprobar que no se prometan acciones o fechas.
    revisar = PromptTemplate.from_template(
        "Revisa este borrador: {borrador}. Conserva el plazo general de 3 días hábiles. "
        "Quita promesas y estados sin verificar. Devuelve solo la respuesta breve."
    )
    modelo = RunnableLambda(lambda entrada: consultar(entrada.to_string()))
    leer = StrOutputParser()
    return (
        resumir | modelo | leer
        | RunnableLambda(lambda texto: {"resumen": texto})
        | redactar | modelo | leer
        | RunnableLambda(lambda texto: {"borrador": texto})
        | revisar | modelo | leer
    )


if __name__ == "__main__":
    mensaje = "Hice el pedido PED-1001 ayer y viajo pronto. ¿Me aseguran que llega mañana?"
    print(construir_cadena().invoke({"mensaje": mensaje}))
