# API de soporte

Dirección local `http://127.0.0.1:8000`. Abre `/docs` para probar las operaciones.

Estos ejemplos usan el modo local. Cada consulta recibe un identificador distinto, que se omite en los ejemplos para poder repetir la comparación.

## GET /salud

Estados documentados 200

Consulta `/salud`

HTTP 200

```json
{
  "estado": "disponible"
}
```

## GET /pedidos/{codigo}

Estados documentados 200, 404, 422

Consulta `/pedidos/PED-1001`

HTTP 200

```json
{
  "codigo": "PED-1001",
  "estado": "en tránsito"
}
```

Consulta `/pedidos/PED-9999`

HTTP 404

```json
{
  "detail": "Pedido sin registro."
}
```

Consulta `/pedidos/123`

HTTP 422

```json
{
  "detail": "Revisa el formato de la solicitud."
}
```

## POST /consultas

Estados documentados 200, 503, 422

Entrada `{"pregunta": "envío"}`

HTTP 200

```json
{
  "respuesta": "El despacho demora 3 días hábiles desde la confirmación de compra. No se realizan entregas los domingos.",
  "fuentes": [
    "despacho.txt"
  ],
  "modo": "local"
}
```

Entrada `{"pregunta": " "}`

HTTP 422

```json
{
  "detail": "Revisa el formato de la solicitud."
}
```
