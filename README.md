# Circuito de APIs encadenadas (tema: videojuegos)

Cada uno tiene un servicio con `GET /cadena` que llama al siguiente. El último llama al primero y el parámetro `paso` corta el círculo.

| Alumno | Framework | Puerto | Llama a | Rama |
|---|---|---|---|---|
| Fernando Melgarejo López | Flask | 8001 | Pablo (8002) | `fernando` |
| Pablo Contreras López | FastAPI | 8002 | Michael (8003) | `pablo` |
| Francisco Michael Fernández Novi | FastAPI | 8003 | Hugo (8004) | `michael` |
| Hugo López de la Coba | Django | 8004 | Álvaro (8005) | `hugo` |
| Álvaro Romero Martinez | Django | 8005 | Fernando (8001) | `alvaro` |

Cada rama contiene `main.py` (el servicio) y `README.md` (framework, puerto, URLs y diagnóstico), ambos en la raíz.

## Cómo funciona

1. Cada servicio lee el parámetro `paso` de la URL.
2. Si `paso >= 5`, corta y devuelve la lista vacía sin llamar a nadie.
3. Si no, llama al siguiente servicio sumando 1 a `paso` (con `timeout`). Si falla, devuelve 503.
4. Devuelve su nombre y su juego delante de la lista que le dio el siguiente.
