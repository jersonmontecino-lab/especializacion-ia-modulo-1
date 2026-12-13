# Cada fila indica riesgo, probabilidad, impacto y control humano.
riesgos = [
    ("Cambio sin autorización", 2, 5, "El ejecutivo valida la solicitud antes de cambiar el pedido."),
    ("Datos personales en la traza", 3, 4, "El responsable técnico revisa los campos antes de exportar."),
    ("Instrucciones en un documento", 3, 4, "El encargado revisa el documento antes de indexarlo."),
    ("Cita sin respaldo", 3, 3, "El ejecutivo coteja la fuente antes de enviar la respuesta dudosa."),
    ("Respuesta incompleta", 2, 3, "El encargado contrasta ambos plazos con el manual."),
    ("Reintentos excesivos", 2, 2, "El responsable técnico revisa los tiempos de espera."),
]


def categoria_riesgo(puntaje):
    if puntaje >= 15:
        return "CRITICO"
    if puntaje >= 9:
        return "ALTO"
    if puntaje >= 4:
        return "MEDIO"
    return "BAJO"


def esta_en_el_limite(p, i):
    vecinos = [(p+1, i), (p-1, i), (p, i+1), (p, i-1)]
    return any(categoria_riesgo(a*b) != categoria_riesgo(p*i)
               for a, b in vecinos if 1 <= a <= 5 and 1 <= b <= 5)


if __name__ == "__main__":
    for riesgo, p, i, control in riesgos:
        print(riesgo, p*i, categoria_riesgo(p*i), control)
        if esta_en_el_limite(p, i):
            print("Conviene una segunda revisión.")
