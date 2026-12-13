import os

import requests
from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse

app = FastAPI()
API = os.getenv("API_INTERNA", "http://127.0.0.1:8000")


@app.get("/", response_class=HTMLResponse)
def inicio():
    return """
<!doctype html><html lang="es"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Consultas de soporte</title>
<style>
body {background:#eff5f5;color:#163b45;font:17px/1.55 system-ui;margin:0}
main {margin:8vh auto;padding:30px;max-width:650px}
section {background:white;border-radius:18px;padding:26px}
textarea,button {font:inherit;border-radius:9px;padding:12px}
textarea {box-sizing:border-box;width:100%;border:1px solid #83a7aa;margin:12px 0}
button {background:#09675e;color:white;border:none;cursor:pointer}
small {color:#35686c} output {display:block;margin-top:1em}
</style>
<main><small>SOPORTE DE PEDIDOS · DATOS DE EJEMPLO</small>
<h1>¿En qué te puedo ayudar?</h1>
<p>Consulta el estado del pedido PED-1001, el plazo de despacho o las condiciones de cambio.</p>
<section><form><label for="pregunta">Escribe tu consulta</label>
<textarea id="pregunta" rows="3" required maxlength="500" placeholder="¿Cuánto demora el envío?"></textarea>
<button>Consultar</button></form><output aria-live="polite"></output></section>
<p><small>Usa solo datos ficticios. Los cambios requieren revisión humana.</small></p></main>
<script>
const salida=document.querySelector('output');
document.querySelector('form').onsubmit=async e=>{
 e.preventDefault();
 salida.textContent='Consultando…';
 try {
 const r=await fetch('/consultas',{method:'POST',headers:{'Content-Type':'application/json'},
 body:JSON.stringify({pregunta:document.querySelector('textarea').value})});
 const dato=await r.json();
 salida.textContent=(dato.respuesta || dato.detail)+(dato.fuentes?.length?' · Fuentes: '+dato.fuentes.join(', '):'');
 } catch {salida.textContent='No se pudo conectar. Vuelve a intentar.'}
};
</script></html>
"""


@app.post("/consultas")
def preguntar(datos: dict):
    try:
        r = requests.post(API + "/consultas", json=datos, timeout=60)
        return JSONResponse(r.json(), status_code=r.status_code)
    except (requests.RequestException, ValueError):
        return JSONResponse({"detail": "Servicio no disponible."}, status_code=503)
