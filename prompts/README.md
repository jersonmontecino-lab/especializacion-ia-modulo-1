# Prueba de consistencia · Unidad 1.5

Quería comprobar si podía usar las respuestas de Gemini desde Python sin tener que corregirlas a mano. Para eso preparé tres consultas de soporte y repetí cada una tres veces.

| Tarea | Datos esperados | Primer ensayo | Segundo ensayo |
|---|---|---:|---:|
| Clasificar un problema de acceso | Categoría en texto y decisión de derivar el caso en verdadero o falso | 3/3 | 3/3 |
| Resumir un problema de conexión | Resumen en texto y número entero de acciones ya realizadas | 1/3 | 3/3 |
| Extraer datos de un error | Código HTTP entero y nombre del servicio en texto | 3/3 | 3/3 |

En dos consultas del primer ensayo se agotó el tiempo de espera. Al revisar la instrucción de resumen también encontré una ambigüedad. Pedía enumerar los pasos cuando necesitaba saber cuántos eran. Lo aclaré y repetí las pruebas con las mismas entradas. En la segunda ronda recibí los nueve objetos con las claves y los tipos esperados. No puedo concluir que el cambio de redacción haya resuelto las demoras de la conexión.

### Archivos

1. [Instrucciones y ejemplos de entrada](banco.py)
2. [Programa que repite y comprueba las consultas](test_consistencia.py)
3. [Resultados del primer ensayo](registro_inicial.json)
4. [Resultados del segundo ensayo](registro_resultados.json)

### Cómo repetir la prueba

Con el [entorno configurado](../README.md), ejecuta desde la carpeta principal del proyecto:

```powershell
python -m prompts.test_consistencia
```

Se realizan nueve llamadas a Gemini y se actualiza el segundo registro. Si quieres comparar otra ejecución, guarda una copia antes. La prueba comprueba la estructura de la respuesta. Para revisar el contenido, compara los ejemplos de entrada con los datos de cada registro.
