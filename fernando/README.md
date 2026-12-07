# Servicio de Fernando Melgarejo López
 
- **Framework:** Flask
- **Puerto:** 8001
- **Mi endpoint:** `http://127.0.0.1:8001/cadena`
- **Servicio al que llamo:** `http://127.0.0.1:8002/cadena` (Pablo Contreras López)
- **Tema:** videojuegos (mi juego: The Legend of Zelda)
 
## Cómo ejecutarlo
 
```
pip install flask requests
python3 main.py
curl "http://127.0.0.1:8001/cadena"
```
 
Si el siguiente servicio está en otro equipo, se cambia la URL sin tocar el código:
 
```
SIGUIENTE="http://IP_DE_PABLO:8002/cadena" python3 main.py
```
 
## Justificación del framework
 Elegi Flasky gracias a ser un codigo ligero y rápida perfecto para principiantes de los APIS solo se necesita un endpoint con `@app.get` luego pocass lineas y sin configuraciones adicionales
## Diagnóstico
 
**¿Qué framework usaste y por qué? Compara con otro.**
He elegido Flask. Frente a FastAPI, Flask no tiene en cuenta los tipos ni genera documentación automática, y el parámetro `paso` hay que convertirlo a mano con `int(request.args.get(...))`, pero a cambio es más simple y conocido. Frente a Django, Flask es mucho más pequeño para un solo endpoint: Django trae ORM, panel de admin y plantillas que aquí no se usan, y exige más configuración.
 
**¿Qué ocurre si Hugo López de la Coba apaga su servicio?**
Hugo apaga su servicio, así que Michael falla al llamarle y devuelve 503. Pablo recibe ese 503 y devuelve también 503, y mi endpoint recibe el de Pablo. Yo no rompo: capturo el error y devuelvo 503 con `{"error": "servicio no disponible", "siguiente": "http://127.0.0.1:8002/cadena"}`. El fallo se propaga en cascada hacia atrás y, en lugar de los 5 nombres, quien lance el circuito desde mi servicio ve un 503, nunca un 500.
 
**¿Por qué hace falta el contador `paso`?**
El circuito es cerrado: el último servicio llama al primero. Sin condición de parada, cada servicio llamaría al siguiente indefinidamente y se generaría un bucle infinito de peticiones que acabaría en timeouts y errores. El contador `paso` sube en cada salto y, al llegar a 5, el servicio responde sin llamar a nadie, así el círculo se corta tras una vuelta exacta.
