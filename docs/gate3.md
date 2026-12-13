# Gate 3 · Asistente de soporte

Pendiente de revisión

2026-12-13T18:17:23.130405+00:00

## Verificación

- PASA · Pruebas. 90 pruebas superadas, una advertencia en 2.63s
- PASA · Pruebas parciales. 23 pruebas superadas en 0.52s
- PASA · Ejemplos de API. Sin mensajes de error
- PASA · Guion. Tiempo estimado con dos minutos de demostración: 318 segundos.
- PASA · Respaldo. 8 de 8 comprobaciones cumplidas en 1.24 segundos de ejecución automática.
- PASA · Configuración. Sin mensajes de error
- PASA · Matriz. 6 de 6 controles de la matriz
- PASA · Riesgos. Pasaron las seis comprobaciones.
- PASA · Enlaces. Los enlaces locales del README tienen destino.
- PASA · Credenciales. Sin coincidencias en los patrones de credenciales revisados.
- REVISAR · Ficha. Falta documentar dos hallazgos de revisión con sus decisiones.
- REVISAR · Transferencia. DEC-7 PENDIENTE
- PASA · Composición. Dos servicios con comprobaciones de salud y puertos locales.
- PASA · Registro. El registro coincide con el código comprobado.
- PASA · Inicio. Los servicios arrancaron y pasaron los controles de salud.
- PASA · Servicios. api, interfaz
- REVISAR · Instalación cruzada. Falta el registro de revisión de la unidad 3.3.
- PASA · Interfaz. 12 de 12 casos cumplidos
- PASA · Registro final. El registro coincide con el código comprobado.

## Condiciones indispensables

- NC-1. Ejecución en Docker. Comprobado.
- NC-2. API validada. Comprobado.
- NC-4. Patrones de credenciales. Comprobado.
- NC-3. Demostración en vivo pendiente ante el evaluador.
El corpus es ficticio. La búsqueda automática de credenciales solo cubre los patrones definidos.

## Entregables

[Código](../servicio/main.py) · [Composición](../compose.yaml) · [Guía](../README.md) · [Pruebas](matriz_pruebas.md) · [Riesgos](matriz_riesgos.md) · [Presentación](presentacion.pptx)

## Pendientes de revisión

El alcance necesita dos hallazgos y sus decisiones. La instalación necesita una revisión independiente o diferida. La transferencia requiere observar a otra persona siguiendo la guía. La demostración automática no sustituye la defensa cronometrada.

## Pauta de evaluación

- Problema, requisitos y arquitectura (10 puntos)
- Funcionamiento de extremo a extremo (25 puntos)
- Integración de IA, orquestación y recuperación (15 puntos)
- FastAPI y Docker (15 puntos)
- Pruebas y calidad (10 puntos)
- Seguridad y trazabilidad (10 puntos)
- Documentación técnica (5 puntos)
- Demostración y defensa (10 puntos)

Umbral de la pauta 60 de 100 puntos.
La verificación técnica no asigna una nota ni acredita la defensa oral.
La integración con Gemini se documentó por separado. La demostración con Docker utiliza el modo local.

[Guion](defensa.md) · [Ensayo](demo_respaldo.md) · [Pruebas](calidad.md) · [Evidencia de Docker](ejecucion_externa.json)
