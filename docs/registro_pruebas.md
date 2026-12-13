# Registro de pruebas HTTP

2026-12-13T14:58:47.432253-03:00

Servicio de soporte en modo local en http://127.0.0.1:8000

Resultado general PASA

| Caso | Método | Ruta | Esperado | Recibido | Resultado |
|---|---|---|---:|---:|---|
| V-01 | GET | /salud | 200 | 200 | PASA |
| V-02 | GET | /pedidos/PED-1001 | 200 | 200 | PASA |
| V-03 | POST | /consultas | 200 | 200 | PASA |
| V-04 | POST | /consultas | 200 | 200 | PASA |
| I-01 | GET | /pedidos/PED-9999 | 404 | 404 | PASA |
| I-02 | POST | /salud | 405 | 405 | PASA |
| I-03 | POST | /consultas | 422 | 422 | PASA |
| I-04 | POST | /consultas | 422 | 422 | PASA |
| I-05 | GET | /pedidos/abc | 422 | 422 | PASA |
| I-06 | POST | /consultas | 422 | 422 | PASA |
