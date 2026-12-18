# Asistente de soporte para pedidos

El asistente responde consultas sobre despachos, cambios y acceso. Usa dos pedidos ficticios y un manual de ejemplo. Las cancelaciones quedan sujetas a revisión humana.

## Gate 3

**[Ver el video de Fix Master (1 minuto)](https://github.com/jersonmontecino-lab/fix-master-cotizador/blob/0c3673b6207cd8b91de42cdfc6e598161df3898d/docs/demostracion-fix-master-60s.mp4)** · [Descargar el MP4](https://github.com/jersonmontecino-lab/fix-master-cotizador/raw/0c3673b6207cd8b91de42cdfc6e598161df3898d/docs/demostracion-fix-master-60s.mp4)

El video recorre la creación de un presupuesto: ingresar el trabajo, revisar las partidas y generar el PDF para el cliente. También muestra qué ocurre si falta la clave del modelo.

| Entregable | Evidencia para revisar |
|---|---|
| **Fix Master · Proyecto propio** | [Guía de ejecución con Docker](https://github.com/jersonmontecino-lab/fix-master-cotizador/blob/660b74ca54e9a4d1f5fb5d7001b765b2c13560c3/docs/evaluacion.md) · [Informe de verificación](https://github.com/jersonmontecino-lab/fix-master-cotizador/blob/660b74ca54e9a4d1f5fb5d7001b765b2c13560c3/docs/gate3.md) · [Presentación de defensa](https://github.com/jersonmontecino-lab/fix-master-cotizador/blob/660b74ca54e9a4d1f5fb5d7001b765b2c13560c3/docs/presentacion_defensa.pptx) |
| **Asistente de soporte · Proyecto del curso** | [Informe y salida del verificador con Docker](docs/gate3.md) · [Presentación ejecutiva](docs/presentacion.pptx) · [Guion de defensa](docs/defensa.md) |

Para reproducir la demo sin claves de API, sigue las [instrucciones para ejecutar ambos proyectos con Docker](#cómo-probar-los-dos-proyectos-en-paralelo). Los resultados locales no sustituyen la evaluación oficial: el asistente de soporte pasó los 12 casos de interfaz y el informe identifica las revisiones todavía pendientes.

## Proyecto propio: cotizador Fix Master

El mismo método de los tres módulos, aplicado a un caso real: un cotizador de obras para una empresa de construcción y reparación. Arma partidas por sistema constructivo, calcula materiales, busca precios en tiendas, redacta la cotización con el formato de la empresa y responde preguntas sobre su manual. Usa FastAPI, RAG, Docker y el modelo simulado sin credenciales, con datos ficticios.

[Abrir el cotizador en GitHub](https://github.com/jersonmontecino-lab/fix-master-cotizador) · [Guía de ejecución](https://github.com/jersonmontecino-lab/fix-master-cotizador/blob/660b74ca54e9a4d1f5fb5d7001b765b2c13560c3/docs/evaluacion.md) · [Presentación](https://github.com/jersonmontecino-lab/fix-master-cotizador/blob/660b74ca54e9a4d1f5fb5d7001b765b2c13560c3/docs/presentacion_defensa.pptx) · [Informe del Gate 3](https://github.com/jersonmontecino-lab/fix-master-cotizador/blob/660b74ca54e9a4d1f5fb5d7001b765b2c13560c3/docs/gate3.md)

El verificador local del cotizador obtuvo 99,4 de 100 con Docker. La prueba utilizó precios y modelo simulados. La calificación oficial corresponde al evaluador.

### Cómo probar los dos proyectos en paralelo

Con Docker Desktop iniciado, abre PowerShell en una carpeta vacía y ejecuta

~~~powershell
git clone --recurse-submodules https://github.com/jersonmontecino-lab/especializacion-ia-modulo-1.git
Set-Location especializacion-ia-modulo-1
docker compose up -d --build --wait
Set-Location proyecto-propio/fix-master-cotizador
$env:MODELO = 'simulado'
$env:PRECIOS = 'simulado'
$env:ANTHROPIC_API_KEY = ''
$env:PUERTO_API = '8030'
$env:PUERTO_INTERFAZ = '8090'
docker compose up -d --build --wait
~~~

Abre el asistente en http://127.0.0.1:8080 y consulta el estado de PED-1001. En el cotizador, abre http://127.0.0.1:8090 y pregunta al manual cómo se paga el trabajo. La respuesta debe citar las condiciones de pago.

Para cerrar ambos servicios desde la misma terminal, ejecuta

~~~powershell
docker compose down
Set-Location ../..
docker compose down
~~~

## Cómo probar la aplicación

1. Con Docker Desktop en ejecución, abre una terminal en la raíz del proyecto y ejecuta `docker compose up -d --build --wait`.
2. Abre [la interfaz](http://127.0.0.1:8080) y pregunta «¿Cuánto demora el envío?». Debes ver un plazo de tres días hábiles y el nombre del archivo de respaldo.
3. Consulta `PED-1001` y prueba `cancelar PED-1001`. El pedido debe seguir en tránsito.
4. Para cerrar la aplicación ejecuta `docker compose down`.

Esta demostración usa el manual local sin credenciales. Para instalar en Python o usar Gemini consulta la [guía de arranque](docs/despliegue.md). Revisa los [resultados con Docker](docs/ejecucion_externa.json) y la [consulta real con Gemini](docs/gate2.md) por separado.

## Guía de revisión

| Unidad | Qué se revisa | Dónde verlo |
|---|---|---|
| 1.4 | Comparación de modelos | [Decisión de arquitectura](docs/decision-arquitectura.md) |
| 1.5 | Instrucciones y salidas en JSON | [Pruebas de consistencia](prompts/README.md) |
| Gate 1 | Instalación y consulta | [Prueba desde cero](docs/ensayo_instalacion.md) |
| 2.1 | Reintentos, costo y errores | [Cliente](cliente.py) y [pruebas](test_cliente.py) |
| 2.2 | [20 respuestas con sus métricas](resultados_metricas.json) y [10 revisiones](revision_manual.json) | [Límites de la métrica](docs/limites_metrica.md) |
| 2.3 | Despachos, cambios y consultas ambiguas | [Rutas y ejemplos](docs/rutas.md) |
| 2.4 | Memoria y límites de las herramientas | [Ejemplo de una sesión](docs/autonomia.md) |
| 2.5 | [Registro de tiempo y consumo](registros_latencia_costo.jsonl) | [Resultados de la comparación](docs/recuperacion.md) |
| 2.6 | Elección de estrategia | [Decisión del bloque 30](decision_personalizacion.md) |
| 2.7 | [Supervisión de versiones](grafo_supervision.py) | [Matriz y pruebas](docs/riesgos.md) |
| Gate 2 | Consulta con dos fuentes | [Ejecución y comprobaciones](docs/gate2.md) |
| 3.1 | Diseño y planificación | [Ficha funcional](docs/ficha_diseno_funcional.md) |
| 3.2 | Pruebas por HTTP | [Diez casos y dos fallos controlados](docs/control_api.md) |
| 3.3 | Interfaz y contenedores | [Instalación y estado de Docker](docs/despliegue.md) |
| 3.4 | Integración local | [Registro](docs/registro_ejecucion.md), [ajustes](docs/bitacora_ajustes.md) y [respaldo](docs/respaldos.md) |
| 3.5 | Validación y riesgos | [Matriz de pruebas](docs/calidad.md) |
| 3.6 | Documentación técnica | [API](docs/api.md) y [decisiones](docs/decisiones.md) |

Para empezar, sigue la [instalación](#instalación). Para repetir todas las pruebas locales ejecuta `python -m pytest -q` desde la carpeta principal. Solo necesitas una clave para las consultas reales.

## Defensa y revisión del Gate 3

[Resultados de los fallos controlados](docs/fallos_controlados.md)

[Presentación](docs/presentacion.pptx) · [Guion](docs/defensa.md) · [Demostración de respaldo](docs/demo_respaldo.md) · [Matriz de pruebas](docs/matriz_pruebas.md) · [Matriz de riesgos](docs/matriz_riesgos.md)

Las [decisiones](docs/decisiones.md) cubren el estado del pedido (D-01), las fuentes (D-02), el modo local (D-03), los dos servicios (D-04) y las cancelaciones (D-05).

Las [limitaciones](docs/limitaciones.md) incluyen la identidad del cliente (L-01), las cifras intercambiadas (L-02), la derivación a soporte (L-03) y los precios fuera del manual (L-04).

Después de instalar las dependencias y abrir Docker Desktop, ejecuta desde la raíz del repositorio los siguientes comandos.

```powershell
python verificar_matriz.py
python verificar_riesgos.py
python verificar_decisiones.py
python verificar_readme.py
python verificar_gate3.py --con-docker --escribir
```

La prueba de transferencia, la revisión de alcance y la revisión cruzada de la instalación siguen pendientes. La defensa en vivo corresponde al participante.

## Unidad 2.1 · Qué pasa si Gemini no responde

En la primera versión, una consulta podía quedarse esperando varios minutos. En [cliente.py](cliente.py) limité la espera de lectura a 10 segundos por intento. Si falla la conexión, hay demasiadas consultas o el servidor falla, el programa espera y vuelve a intentar hasta completar tres intentos. Si la clave no tiene permiso, avisa de inmediato.

Para revisar el ejercicio desde la carpeta del proyecto, activa el entorno virtual y ejecuta lo siguiente.

```powershell
python -m pip install -r requirements.txt
python -m pytest test_cliente.py -v
```

Las [17 pruebas](test_cliente.py) simulan las respuestas del servicio. Permiten comprobar cómo se manejan las preguntas vacías, los reintentos y el cálculo del costo sin gastar saldo.

Para hacer una consulta real, configura la clave en `.env` como se explica más abajo y ejecuta `python cliente.py`. Al terminar verás la respuesta y el costo estimado en dólares. Si el proveedor solo informa el total de tokens, el cálculo usa la tarifa de entrada y puede subestimar el costo.

## Gate 1 · Cómo revisar el trabajo

La aplicación recibe una pregunta en la terminal y muestra la respuesta de Gemini. También permite probar tres tareas de soporte con datos de ejemplo.

- [Consulta y manejo de errores](src/consumir_api.py)
- [Recorrido de una pregunta](docs/flujo_gate1.png)
- [Por qué se eligió el modelo](docs/decision-arquitectura.md)
- [Resultados de las nueve consultas](prompts/registro_resultados.json)
- [Prueba desde una instalación limpia](docs/ensayo_instalacion.md)

### Recorrido por las entregas

| Unidad | Qué hice | Dónde revisarlo |
|---|---|---|
| 1.4 | Comparé dos modelos con las mismas preguntas y medí el tiempo de respuesta. | [Decisión y diagrama en su versión original](https://github.com/jersonmontecino-lab/especializacion-ia-modulo-1/blob/c3f6dbf66122e63b7ad937420f034b80f7b021c3/docs/decision-arquitectura.md) |
| 1.5 | Probé tres tareas de soporte y revisé los datos que devolvió cada una. | [Banco y resultados de ambas pruebas](prompts/README.md) |
| 1.6 | Instalé el proyecto en un entorno nuevo y ejecuté una consulta. | [Prueba de instalación y respuesta real](docs/ensayo_instalacion.md) |

## Requisitos

- Python instalado. Versión utilizada: 3.14.7.
- Git instalado.
- Una clave de Gemini solo para las consultas generativas.
- Acceso a internet para realizar las consultas.

Los comandos siguientes están preparados para Windows PowerShell.

## Instalación

### 1. Clonar el repositorio

```powershell
git clone https://github.com/jersonmontecino-lab/especializacion-ia-modulo-1.git plantilla-repositorio-base
cd plantilla-repositorio-base
```

### 2. Crear el entorno virtual

```powershell
python -m venv venv
```

### 3. Activar el entorno virtual

```powershell
.\venv\Scripts\Activate.ps1
```

Si PowerShell bloquea la ejecución del archivo, permite su ejecución
durante la sesión actual y vuelve a activar el entorno:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\venv\Scripts\Activate.ps1
```

Al activarse, la terminal muestra `(venv)` al principio de la línea.

### 4. Instalar las dependencias

```powershell
python -m pip install -r requirements.txt
```

### 5. Verificar el entorno

```powershell
python -c "import requests; from google import genai; from dotenv import load_dotenv; print('Entorno configurado correctamente')"
```

Este comando comprueba que las dependencias pueden importarse.
No realiza una consulta a Gemini.

### 6. Configurar la clave de API para Gemini

Copia la plantilla de configuración:

```powershell
Copy-Item .env.example .env
```

Este paso se realiza en una instalación nueva. Si ya tienes un archivo
`.env` configurado, conserva ese archivo.

Abre `.env` en un editor y reemplaza el valor de ejemplo:

```dotenv
GEMINI_API_KEY=tu_llave_aqui
```

Las instalaciones anteriores pueden seguir usando `API_KEY` si no se define `GEMINI_API_KEY`. La clave real se guarda únicamente en `.env`. Este archivo está excluido
del control de versiones mediante `.gitignore`.

## Ejecutar una consulta

Desde la raíz del proyecto, con el entorno virtual activado:

```powershell
python src/consumir_api.py
```

Cuando aparezca `Escribe tu pregunta:`, escribe una pregunta y presiona Enter.

Ejemplo:

```text
Escribe tu pregunta: Explica qué es una API en una sola frase.

Respuesta:
[Texto generado por Gemini]
```

El texto generado puede variar en cada ejecución.

El programa realiza una consulta por ejecución. Para hacer otra pregunta,
ejecuta nuevamente el mismo comando.

## Organización del código

El archivo principal es `src/consumir_api.py`.

| Función | Responsabilidad |
|---|---|
| `obtener_clave()` | Obtiene y valida la clave de API desde las variables de entorno. |
| `armar_peticion(pregunta_usuario, system_instruction, response_schema=None)` | Valida la pregunta y prepara la URL y el cuerpo de la petición. |
| `enviar_peticion(url, cuerpo)` | Agrega el encabezado de autenticación, envía la petición HTTP, comprueba su estado y convierte la respuesta JSON; maneja errores de comunicación y formato. |
| `extraer_texto(datos)` | Reúne el texto generado y maneja campos faltantes, estructuras inesperadas o respuestas sin texto. |
| `parsear_respuesta_json(texto)` | Retira las marcas de Markdown y exige un objeto JSON válido. |
| `calcular_costo(datos, precio_entrada, precio_salida)` | Estima el costo en USD a partir de los tokens de uso y precios por token. Se utiliza en las pruebas. |
| `consultar_modelo(pregunta)` | Coordina la construcción de la petición, su envío y la extracción del resultado. |

Las funciones devuelven sus resultados mediante `return`.
La entrada por teclado y la impresión del resultado se realizan en el
bloque `if __name__ == "__main__":`.

Esto permite importar las funciones desde otro archivo sin ejecutar
automáticamente una consulta.

## Validaciones y manejo de errores

El programa contempla los siguientes casos:

- Preguntas que no sean texto.
- Preguntas vacías o formadas únicamente por espacios.
- Clave de API ausente o sin configurar.
- Tiempo de espera agotado.
- Errores de conexión.
- Estados HTTP de error.
- Respuestas que no contienen JSON válido.
- Campos o candidatos faltantes en la respuesta.
- Estructuras inesperadas o respuestas sin texto generado.

La validación de entrada se realiza antes de preparar la petición.

Los errores se manejan dentro de la función responsable de cada operación.
El bloque principal captura `ValueError` y `RuntimeError` para mostrar un
mensaje comprensible al usuario.

## Verificaciones realizadas

Durante el desarrollo se comprobó:

- Reconstrucción del entorno desde una copia nueva del repositorio.
- Importación de las dependencias.
- Exclusión de `.env` y `venv/` mediante `.gitignore`.
- Petición autenticada desde Thunder Client.
- Consulta real a Gemini desde Python.
- Construcción de la petición y extracción de texto con datos de prueba.
- Rechazo de preguntas vacías y valores que no sean texto.
- Extracción de una respuesta dividida en varias partes.
- Detección de una respuesta sin texto.
- Manejo de errores simulados de conexión, JSON inválido y campos faltantes.
- Rechazo de una credencial inválida mediante una petición real.
- Consulta exitosa con la credencial correcta después de las pruebas.

## Estructura del repositorio

- `src/`: código fuente del proyecto.
- `docs/`: documentación y evidencias.
- `prompts/`: instrucciones, prueba de consistencia y resultados de cada ensayo.
- `tests/`: carpeta reservada para pruebas del proyecto.
- `requirements.txt`: dependencias y versiones del entorno.
- `.env.example`: plantilla de configuración sin credenciales reales.
- `.gitignore`: archivos y carpetas excluidos del control de versiones.
- `README.md`: instrucciones de instalación, uso y verificación.

El archivo `.env` y el entorno virtual `venv/` se crean localmente y
no forman parte del repositorio.

## Evidencias

### Unidad 1.2

- [Documentación de la petición autenticada](docs/prueba_api.md).
- [Captura de la petición autenticada](docs/evidencia_peticion_autenticada.png).

### Unidad 1.3

- [Consulta desde Python](docs/evidencia_consulta_python.png).
- [Credencial inválida, entrada vacía y consulta exitosa](docs/evidencia_validaciones_python.png).
- [Historial y sincronización de la unidad 1.3](docs/evidencia_commit_final_u13.png).

### Unidad 1.4

- [Diagrama original del bloque 8](docs/diagrama_arquitectura.png)
- [Elección de modelo, tiempos medidos y costos](docs/decision-arquitectura.md)

### Unidad 1.5 · Banco de instrucciones

Desde la raíz del repositorio, con el entorno activado y la clave configurada, ejecuta:

```powershell
python -m prompts.test_consistencia
```

El [banco de instrucciones](prompts/banco.py) clasifica, resume y extrae datos de solicitudes de soporte. El [programa de prueba](prompts/test_consistencia.py) realiza nueve llamadas reales y reemplaza el [registro de resultados](prompts/registro_resultados.json). Puede consumir cuota. Comprueba que cada salida sea un objeto JSON con las claves y tipos requeridos. Esta prueba mide estructura, no garantiza exactitud semántica.

En el [primer ensayo](prompts/registro_inicial.json) hubo dos tiempos de espera al resumir. Aclaré que el campo `intentos` es una cantidad entera y repetí las nueve consultas. El segundo ensayo obtuvo 3/3 por tarea. La comparación no permite atribuir la mejora de disponibilidad al cambio de instrucciones.

El [flujo actualizado](docs/flujo_gate1.png) ubica la autenticación en `enviar_peticion`. El diagrama de la U1.4 corresponde a la versión previa a la separación de las instrucciones del sistema.

## Protección de credenciales

- La clave se carga desde `.env` mediante `python-dotenv`.
- La autenticación se envía mediante el encabezado `x-goog-api-key`.
- No se escribe la clave directamente en el código.
- No se incluye la clave en capturas ni en documentación.
- `.env.example` conserva únicamente un valor de ejemplo.

Para comprobar que Git ignora el archivo local:

```powershell
git check-ignore -v .env
```

Para comprobar que no está registrado en el repositorio:

```powershell
git ls-files -- .env
```

El segundo comando no debe mostrar ningún archivo.

## Información adicional

### Configuración utilizada

El módulo utiliza el modelo `gemini-3.1-flash-lite` con
`thinkingLevel` configurado en `low`.

La petición utiliza:

```python
timeout=(10, 360)
```

Esto establece 10 segundos para conectar y 360 segundos de espera de
lectura. No representa un límite total exacto de duración de la operación.

Durante las pruebas se observaron respuestas que tardaron varios minutos.
Ampliar la espera permite tolerar esa demora, pero no acelera el servicio.

### Datos en tiempo real

Esta implementación no incorpora búsqueda web ni una fuente externa de
datos en tiempo real. Por ello, no garantiza respuestas actuales sobre
clima, noticias u otros datos que cambien constantemente.

### Actualizar las dependencias

Si instalas nuevas dependencias, registra el entorno en UTF-8 con:

```powershell
python -c "import subprocess, sys; from pathlib import Path; paquetes=subprocess.check_output([sys.executable, '-m', 'pip', 'freeze'], text=True); Path('requirements.txt').write_text(paquetes, encoding='utf-8')"
```

### Desactivar el entorno virtual

Al terminar de trabajar:

```powershell
deactivate
```