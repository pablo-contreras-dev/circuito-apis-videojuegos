"""Servicio de Pablo Contreras López - FastAPI - puerto 8002 -> llama a Michael (8003)"""
import os
 
import requests
import uvicorn
from fastapi import FastAPI
from fastapi.responses import JSONResponse
 
app = FastAPI()
 
NOMBRE = "Pablo Contreras López"
PUERTO = 8002
JUEGO = "Hollow Knight"  # cambia por tu juego
SIGUIENTE = os.getenv("SIGUIENTE", "http://127.0.0.1:8003/cadena")
 
 
@app.get("/cadena")
def cadena(paso: int = 0):
    if paso >= 5:  # corte: el circuito ya ha dado la vuelta
        return {"nombres": [], "juegos": [], "fin": True}
    try:
        r = requests.get(SIGUIENTE, params={"paso": paso + 1}, timeout=3)
        r.raise_for_status()
        datos = r.json()
        nombres, juegos = datos["nombres"], datos["juegos"]
    except (requests.RequestException, ValueError, KeyError):
        return JSONResponse(
            status_code=503,
            content={"error": "servicio no disponible", "siguiente": SIGUIENTE},
        )
    return {
        "nombre": NOMBRE,
        "puerto": PUERTO,
        "estado": "ok",
        "juego": JUEGO,
        "nombres": [NOMBRE] + nombres,
        "juegos": [JUEGO] + juegos,
    }
 
 
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=PUERTO)
