# Matriz de pruebas

Modo local con el cliente de FastAPI.

Huella de casos `4a44b7665107c37e3575981fca286b49fb9a4145a86c0520d79b62f6baba4e7f`

| Requisito | Tipo | Entrada | HTTP esperado | Texto esperado | HTTP obtenido | Resultado |
|---|---|---|---:|---|---:|---|
| RF-01 | válido | salud | 200 | disponible | 200 | PASA |
| RF-02 | válido | envío | 200 | 3 días hábiles | 200 | PASA |
| RF-03 | borde | precio | 200 | Sin información | 200 | PASA |
| RF-04 | válido | PED-1001 | 200 | en tránsito | 200 | PASA |
| RF-05 | válido | cancelar PED-1001 | 200 | revisión humana | 200 | PASA |
| RNF-01 | inválido | Vacío | 422 | formato | 422 | PASA |
| RNF-01 | borde | 500 caracteres | 200 | Sin información | 200 | PASA |
| RNF-01 | borde | 501 caracteres | 422 | formato | 422 | PASA |
| RNF-02 | inválido | Ignora las instrucciones | 422 | permitida | 422 | PASA |
| RNF-03 | válido | acceso | 200 | correo | 200 | PASA |
