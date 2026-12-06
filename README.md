# Circuito de APIs encadenadas (tema: videojuegos)

Cada uno tiene un servicio con `GET /cadena` que llama al siguiente. El último llama al primero y el parámetro `paso` corta el círculo.

| Alumno | Framework | Puerto | Llama a | Rama |
|---|---|---|---|---|
| Fernando Melgarejo López | Flask | 8001 | Pablo (8002) | `fernando` |
| Pablo Contreras López | FastAPI | 8002 | Michael (8003) | `pablo` |
| Francisco Michael Fernández Novi | FastAPI | 8003 | Hugo (8004) | `michael` |
| Hugo López de la Coba | Django | 8004 | Álvaro (8005) | `hugo` |
| Álvaro Romero Martinez | Django | 8005 | Fernando (8001) | `alvaro` |

Cada rama tiene una carpeta con su nombre que contiene `main.py` (el servicio) y `README.md` (framework, puerto, URLs y diagnóstico).

## Cómo funciona

1. Cada servicio lee el parámetro `paso` de la URL.
2. Si `paso >= 5`, corta y devuelve la lista vacía sin llamar a nadie.
3. Si no, llama al siguiente servicio sumando 1 a `paso` (con `timeout`). Si falla, devuelve 503.
4. Devuelve su nombre y su juego delante de la lista que le dio el siguiente.
EOF
echo "venv/" > .gitignore
git add README.md .gitignore
git commit -m "commit inicial"
git push -u origin main

Parte 2: tu rama con tu código y tu README

git checkout -b pablo
cat > pablo/README.md << 'EOF'
# Servicio de Pablo Contreras López

- **Framework:** FastAPI
- **Puerto:** 8002
- **Mi endpoint:** `http://127.0.0.1:8002/cadena`
- **Servicio al que llamo:** `http://127.0.0.1:8003/cadena` (Francisco Michael Fernández Novi)
- **Tema:** videojuegos (el servicio devuelve también mi juego)

## Cómo ejecutarlo

```
pip install fastapi uvicorn requests
python3 main.py
curl "http://127.0.0.1:8002/cadena"
```

Si el siguiente servicio está en otro equipo, se cambia la URL sin tocar el código:

```
SIGUIENTE="http://IP_DE_MICHAEL:8003/cadena" python3 main.py
```

## Justificación del framework

Elegí FastAPI porque valida y convierte los parámetros de la consulta solo con las anotaciones de tipo (`paso: int`), genera documentación automática en `/docs` y el código queda más corto que en Django para un microservicio de un solo endpoint.

## Diagnóstico

**¿Qué framework usaste y por qué? Compara con otro.**
FastAPI. Frente a Flask, valida los tipos automáticamente (en Flask hay que hacer `int(request.args.get(...))` a mano) y da documentación en `/docs` sin configurar nada. Frente a Django, necesita mucho menos código y estructura para un microservicio de un solo endpoint, ya que Django incluye ORM, admin y plantillas que aquí no se usan.

**¿Qué ocurre si Hugo López de la Coba apaga su servicio?**
Michael intenta llamar a Hugo y la petición falla (conexión rechazada o timeout de 3 s). Michael captura el error y responde 503 con `{"error": "servicio no disponible", "siguiente": ".../8004/cadena"}`. Mi endpoint recibe ese 503 de Michael y también devuelve 503 (apuntando a Michael), igual que Fernando con el mío. El fallo se propaga en cascada hacia atrás y Fernando recibe un 503 en lugar de los 5 nombres, sin romper ni dar 500.

**¿Por qué hace falta el contador `paso`?**
Porque el circuito es cerrado: el último llama al primero. Sin condición de parada, cada servicio llamaría al siguiente indefinidamente, entrando en un bucle infinito de peticiones que acabaría en timeouts y errores. El contador hace que, al llegar a 5 saltos, el servicio responda sin llamar a nadie y el círculo se corte tras dar una vuelta exacta.
EOF
git add pablo
git commit -m "servicio y README de Pablo"
git push -u origin pablo