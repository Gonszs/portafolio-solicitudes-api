# Gestor de Solicitudes TI (Web + API REST + SQL)

Aplicación web full-stack desarrollada como proyecto la conexión entre un frontend en JavaScript, una API REST en python y una base de datos relacional SQL.

## Tecnologías utilizadas
**frontend:** HTML, CSS y JavaScript (`fetch()` para consumo de API).
**backend:** Python con FastAPI y Uvicorn.
**base de datos:** SQLite (SQL relacional con llave foránea).

## Estructura del proyecto
`schema.sql`: creación de las tablas `areas` y `solicitudes` con relación `FOREIGN KEY` y datos iniciales.
`consultas.sql`: consultas SQL de ejemplo usando `INNER JOIN`, `LEFT JOIN`, `GROUP BY` y `WHERE`.
`main.py`: API REST con endpoints para listar áreas, listar solicitudes (`GET`), crear (`POST`) y eliminar (`DELETE`).
`static/index.html`: interfaz web conectada a los endpoints de la API.

## Endpoints principales
`GET /` — Interfaz web.
`GET /docs` — Documentación interactiva Swagger generada por FastAPI.
`GET /api/areas` — Obtiene las áreas registradas.
`GET /api/solicitudes` — Lista las solicitudes unidas con su área (`INNER JOIN`).
`POST /api/solicitudes` — Crea una nueva solicitud en la base de datos.
`DELETE /api/solicitudes/{id}` — Elimina una solicitud por ID.

## Ejecución local
```bash
python -m venv venv
pip install -r requirements.txt
uvicorn main:app --reload