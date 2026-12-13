# Decisión de arquitectura · Asistente de consultas por consola

Unidad 1.4 · Bloque 9 · 13 de diciembre de 2026

## 1. Modelo elegido

Elegí **Gemini 3.1 Flash-Lite** (`gemini-3.1-flash-lite`) para responder preguntas breves de programación. En las tres pruebas de latencia, el tiempo medio de espera bajó de 78,008 a 7,905 segundos. La persona que usa la consola espera la respuesta antes de continuar, por lo que prioricé ese tiempo.

## 2. Diagrama de arquitectura

![Flujo desde la pregunta hasta la respuesta, con credencial, errores y costo](diagrama_arquitectura.png)

En [consumir_api.py](../src/consumir_api.py), `consultar_modelo()` coordina el armado, el envío y la extracción del texto. La clave se carga desde el archivo local `.env`. El cálculo de costo usa el JSON que devuelve `enviar_peticion()` antes de extraer el texto. Lo ejecuté en las pruebas, mientras que la consola muestra solo la respuesta o el mensaje de error.

## 3. Comparación de candidatos

| Criterio | Gemini 3.8 Flash | Gemini 3.1 Flash-Lite |
|---|---:|---:|
| Entrada de texto en USD por 1.000 tokens | 0,00075 | 0,00025 |
| Salida en USD por 1.000 tokens | 0,00375 | 0,00150 |
| Latencia promedio observada | 78,008 s | 7,905 s |
| Costo medio estimado por consulta de prueba | USD 0,00012075 | USD 0,00023775 |
| Calidad en la definición de API | Explicó el intercambio estandarizado con la analogía de un puente. | Identificó reglas y protocolos. En dos respuestas presentó la seguridad como algo inherente, lo que requiere matiz. |

Usé las tarifas estándar de pago para texto, sin caché, publicadas por Google para [3.8 Flash](https://ai.google.dev/gemini-api/docs/pricing#gemini-3.8-flash) y [3.1 Flash-Lite](https://ai.google.dev/gemini-api/docs/pricing#gemini-3.1-flash-lite). Dividí la tarifa por millón entre 1.000 para completar la tabla. La de 3.8 Flash corresponde al período hasta el 31 de diciembre de 2026. Son estimaciones a tarifa de lista, no cargos comprobados en la cuenta.

### Medición de latencia y costo

Alterné ambos modelos durante tres rondas con la misma pregunta, «Explica qué es una API en una sola frase.», y `thinkingLevel` en `low`. Medí con `time.perf_counter()` desde antes de llamar a `enviar_peticion()` hasta recibir el JSON procesado. El promedio incluye las tres respuestas de cada modelo y no incluye las pruebas adicionales de calidad.

| Modelo | Ronda | Segundos | Entrada | Salida visible | Razonamiento | USD estimados |
|---|---:|---:|---:|---:|---:|---:|
| 3.8 Flash | 1 | 72,211 | 11 | 30 | 0 | 0,00012075 |
| 3.1 Flash-Lite | 1 | 10,902 | 11 | 32 | 112 | 0,00021875 |
| 3.8 Flash | 2 | 100,044 | 11 | 30 | 0 | 0,00012075 |
| 3.1 Flash-Lite | 2 | 5,948 | 11 | 31 | 128 | 0,00024125 |
| 3.8 Flash | 3 | 61,769 | 11 | 30 | 0 | 0,00012075 |
| 3.1 Flash-Lite | 3 | 6,864 | 11 | 31 | 136 | 0,00025325 |

La función `calcular_costo()` lee `usageMetadata`. Multiplica `promptTokenCount` por el precio unitario de entrada y suma el costo de salida, que incluye `candidatesTokenCount` y `thoughtsTokenCount` cuando aparece. Por ejemplo, en la primera ronda de Flash-Lite, (11 × 0,25 + (32 + 112) × 1,50) / 1.000.000 = 0,00021875 USD.

### Calidad en situaciones de uso

Evalué precisión, brevedad y utilidad para alguien que está aprendiendo a programar. Ambos modelos respondieron la pregunta sobre API en una frase. También probé estas consultas por separado.

- **«En una frase, ¿qué significa el error HTTP 429 y qué debe hacer mi programa?»** Flash-Lite identificó el exceso de solicitudes y recomendó esperar según `Retry-After`. Faltó aclarar que ese encabezado puede estar ausente. Flash devolvió HTTP 503 en los tres primeros intentos. En la verificación posterior respondió en 85,009 s. Identificó el límite, sugirió respetar `Retry-After` si está disponible y reintentar progresivamente. Su indicación de reintento fue más completa.
- **«En una frase, ¿por qué debe excluirse el archivo .env de Git?»** Flash-Lite explicó el riesgo de dejar claves y contraseñas en el historial. Flash volvió a devolver HTTP 503 en los tres intentos. Registré esos fallos de disponibilidad por separado, sin asignar una nota al contenido ausente.

## 4. Justificación

Flash-Lite redujo la espera media aproximadamente un 90 % en la pregunta repetida. Aunque sus tarifas por token son menores, empleó suficientes tokens de razonamiento para que cada respuesta costara casi el doble. Al proyectar los promedios a 1.000 consultas iguales, la diferencia sería de unos USD 0,117. En esta aplicación de uso individual acepto esa diferencia a cambio de una interacción más rápida.

## 5. Alternativa descartada y por qué

Descarté **Gemini 3.8 Flash** para esta versión. Su explicación de API fue consistente y costó menos por consulta, pero incluso su mejor tiempo en esa prueba fue de 61,769 segundos. Los errores 503 limitaron la comparación de calidad y no demuestran que el modelo falle siempre. Repetiría la comparación antes de aumentar el volumen de uso o cambiar a preguntas más extensas.
