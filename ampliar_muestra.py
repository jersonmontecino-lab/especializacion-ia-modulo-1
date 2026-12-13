import json
from pathlib import Path

from cliente import consultar_modelo
from pipeline import metricas

raiz = Path(__file__).resolve().parent
destino = raiz / "resultados_metricas.json"

preguntas = [
    ("El retiro en tienda es gratis. ¿Cuánto cuesta retirar?", "El retiro en tienda es gratis."),
    ("La tienda abre a las 10. ¿A qué hora abre?", "Abre a las 10."),
    ("El pedido PED-1002 está en preparación. ¿Ya salió?", "No, el pedido PED-1002 sigue en preparación."),
    ("El pedido PED-1003 fue entregado. ¿Qué estado figura?", "El pedido PED-1003 fue entregado."),
    ("Solo aceptamos tarjetas. ¿Puedo pagar en efectivo?", "No aceptamos efectivo."),
    ("El comprobante llega por correo. ¿Dónde busco la boleta?", "Revisa tu correo electrónico."),
    ("La garantía dura 6 meses. ¿Cuánto dura la garantía?", "La garantía dura 6 meses."),
    ("Se exige boleta y caja para cambiar el producto. ¿Qué debo llevar?", "Debes presentar la boleta y la caja."),
    ("El local cierra los feriados. ¿Puedo retirar un día feriado?", "No hay retiro en feriados."),
    ("El envío cuesta 3000 pesos. ¿Cuánto se paga por envío?", "El envío cuesta 3000 pesos."),
    ("Solo se puede anular antes del despacho. ¿Puedo anular después del despacho?", "Después del despacho no se puede anular."),
    ("El reembolso tarda 5 días hábiles. ¿Cuándo recibiré el dinero?", "El reembolso tarda 5 días hábiles."),
    ("Para rastrear el envío se necesita el código del pedido. ¿Qué dato necesito?", "Necesitas el código del pedido."),
    ("El soporte atiende de lunes a viernes. ¿Atienden el sábado?", "No atendemos los sábados."),
    ("El cupón vence el 30 de junio. ¿Hasta cuándo sirve?", "El cupón vence el 30 de junio."),
]


def calcular_metricas(referencia, respuesta):
    precision, cobertura, f1 = metricas(respuesta, referencia)
    return {"precision": precision, "cobertura": cobertura, "f1": f1}


def ampliar():
    origen = destino if destino.exists() else raiz / "salidas.json"
    casos = json.loads(origen.read_text(encoding="utf8"))
    for caso in casos:
        caso.update(calcular_metricas(caso["referencia"], caso["respuesta"]))
    for pregunta, referencia in preguntas:
        if any(c["pregunta"] == pregunta for c in casos):
            continue
        respuesta = consultar_modelo(pregunta, "Responde en una frase breve solo con los datos dados.")
        casos.append({"pregunta": pregunta, "referencia": referencia, "respuesta": respuesta,
                      **calcular_metricas(referencia, respuesta)})
        destino.write_text(json.dumps(casos, ensure_ascii=False, indent=2), encoding="utf8")
        print(len(casos), "respuestas guardadas", flush=True)


if __name__ == "__main__":
    ampliar()
