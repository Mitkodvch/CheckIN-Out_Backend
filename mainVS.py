from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime

app = FastAPI()

# "Base de datos" temporal en memoria
accesos = []

class Acceso(BaseModel):
    uid: str
    usuario: str | None = None
    autorizado: bool
    dispositivoId: str

@app.post("/api/acceso")
def registrar_acceso(acceso: Acceso):
    registro = {
        "uid": acceso.uid,
        "usuario": acceso.usuario,
        "autorizado": acceso.autorizado,
        "dispositivoId": acceso.dispositivoId,
        "timestamp": datetime.now().isoformat()
    }
    accesos.append(registro)
    print("Nuevo acceso:", registro)
    return {"ok": True}

@app.get("/api/accesos")
def listar_accesos():
    return accesos
