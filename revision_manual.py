import json
from pathlib import Path

casos = json.loads(Path("resultados_metricas.json").read_text(encoding="utf8"))
notas = {
    1: "Demora y tarda expresan el mismo plazo de 3 días hábiles.",
    2: "Coinciden el código PED-1001 y el estado en tránsito.",
    4: "La respuesta niega el despacho dominical según la condición del ejercicio.",
    6: "Confirma que retirar en tienda es gratis.",
    11: "Indica el correo electrónico y aclara que allí se busca la boleta.",
    12: "Conserva los seis meses de garantía.",
    14: "Indica que no se puede retirar y explica el cierre del local en feriados.",
    15: "Se mantiene el monto de 3000 pesos y el concepto de envío.",
    18: "Identifica el código del pedido como el dato necesario.",
    19: "Confirma que soporte no atiende el sábado. Concuerda con el horario de lunes a viernes.",
}

revision_manual = []
for numero, nota in notas.items():
    caso = casos[numero - 1]
    revision_manual.append({
        "caso": numero, "consulta": caso["pregunta"], "f1": caso["f1"],
        "correccion_factual": "sí", "completitud": "sí", "contradiccion": "no", "nota": nota,
    })

if __name__ == "__main__":
    Path("revision_manual.json").write_text(
        json.dumps(revision_manual, ensure_ascii=False, indent=2), encoding="utf8")
    print(len(revision_manual), "casos revisados")
