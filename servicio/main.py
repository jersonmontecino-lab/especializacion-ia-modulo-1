import os

from fastapi import FastAPI, HTTPException, Path
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field
from requests import RequestException

from servicio.logica import PEDIDOS, responder

app = FastAPI(title="Soporte de pedidos", version="1.0")


class Consulta(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    pregunta: str = Field(min_length=1, max_length=500)


class Resultado(BaseModel):
    trace_id: str
    respuesta: str
    fuentes: list[str]
    modo: str


@app.exception_handler(RequestValidationError)
async def entrada_invalida(request, exc):
    return JSONResponse(status_code=422, content={"detail": "Revisa el formato de la solicitud."})


@app.get("/salud")
def salud():
    return {"estado": "disponible"}


@app.get("/pedidos/{codigo}", responses={404: {"description": "Pedido inexistente"}})
def pedido(codigo: str = Path(pattern=r"^PED-\d{4}$")):
    if codigo not in PEDIDOS:
        raise HTTPException(404, "Pedido sin registro.")
    return {"codigo": codigo, "estado": PEDIDOS[codigo]}


@app.post("/consultas", response_model=Resultado, responses={503: {"description": "Servicio no disponible"}})
def consultas(datos: Consulta):
    try:
        return responder(datos.pregunta, os.getenv("MODO", "local"))
    except ValueError:
        raise HTTPException(422, "Consulta no permitida.") from None
    except (RuntimeError, RequestException, OSError):
        raise HTTPException(503, "Servicio no disponible.") from None
