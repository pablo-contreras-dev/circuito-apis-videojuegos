"""Servicio de Fernando Melgarejo López - Flask - puerto 8001 -> llama a Pablo (8002)

Qué hace: expone GET /cadena. Ese endpoint llama al servicio del siguiente
compañero, añade mi nombre y mi juego a la lista que me devuelve y la pasa hacia
atrás. El parámetro "paso" cuenta los saltos para que el circuito no sea infinito.

Cómo ejecutarlo:  python3 main.py   (desde el terminal, no desde Jupyter)
"""
import os                                   # para leer la variable de entorno SIGUIENTE

import requests                             # para hacer la llamada HTTP al siguiente servicio
from flask import Flask, jsonify, request   # jsonify: devuelve JSON; request: datos de la petición (?paso=N)

app = Flask(__name__)                       # crea la aplicación web

# ---- Datos de MI servicio (es lo único que cambia entre compañeros) ----
NOMBRE = "Fernando Melgarejo López"
PUERTO = 8001
JUEGO = "The Legend of Zelda"  # cambia por tu juego

# URL del siguiente servicio de la cadena. Por defecto apunta a este mismo equipo.
# Si el compañero está en otro PC no hace falta tocar el código: se arranca con
#   SIGUIENTE="http://IP_DEL_COMPAÑERO:8002/cadena" python3 main.py
SIGUIENTE = os.getenv("SIGUIENTE", "http://127.0.0.1:8002/cadena")


@app.get("/cadena")                         # GET /cadena ejecuta esta función
def cadena():
    # En Flask hay que leer ?paso=N y convertirlo a int a mano (si no viene, 0).
    paso = int(request.args.get("paso", 0))

    # 1) CONDICIÓN DE PARADA: si ya hemos dado la vuelta (5 saltos), no llamamos a nadie.
    #    Sin esto el circuito es un bucle infinito, porque el último llama al primero.
    if paso >= 5:
        return jsonify({"nombres": [], "juegos": [], "fin": True})

    # 2) LLAMAR AL SIGUIENTE sumando 1 al contador. timeout=3: si no contesta en 3 s, deja de esperar.
    try:
        r = requests.get(SIGUIENTE, params={"paso": paso + 1}, timeout=3)
        r.raise_for_status()                # si el siguiente devolvió un error HTTP (por ejemplo 503), salta al except
        datos = r.json()                    # convierte la respuesta en un diccionario de Python
        nombres, juegos = datos["nombres"], datos["juegos"]
    except (requests.RequestException, ValueError, KeyError):
        # RequestException: no conecta, timeout o error HTTP. ValueError: no era JSON. KeyError: faltan campos.
        # En vez de romper (error 500) devolvemos 503 "servicio no disponible", como pide la actividad.
        return jsonify({"error": "servicio no disponible", "siguiente": SIGUIENTE}), 503

    # 3) RESPUESTA: mis datos + la lista que me devuelve el siguiente, con mi nombre PRIMERO.
    #    Así, al volver hacia atrás, la lista se va completando en el orden de la cadena.
    return jsonify({
        "nombre": NOMBRE,
        "puerto": PUERTO,
        "estado": "ok",
        "juego": JUEGO,
        "nombres": [NOMBRE] + nombres,
        "juegos": [JUEGO] + juegos,
    })


if __name__ == "__main__":
    # host="0.0.0.0" -> acepta conexiones de otros equipos, no solo de este.
    app.run(host="0.0.0.0", port=PUERTO)
