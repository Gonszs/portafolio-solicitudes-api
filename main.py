import sqlite3
from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "datos.db"
SCHEMA_PATH = BASE_DIR / "schema.sql"
STATIC_DIR = BASE_DIR / "static"

app = FastAPI(title="API Solicitudes")


def conectar():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def iniciar_bd():
    conn = conectar()
    tabla = conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name='solicitudes'"
    ).fetchone()
    if tabla is None:
        with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
            conn.executescript(f.read())
        conn.commit()
    conn.close()


iniciar_bd()


class NuevaSolicitud(BaseModel):
    titulo: str
    estado: str = "Pendiente"
    area_id: int


@app.get("/")
def pagina_inicio():
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/api/areas")
def obtener_areas():
    conn = conectar()
    filas = conn.execute("SELECT id, nombre FROM areas").fetchall()
    conn.close()
    return [dict(fila) for fila in filas]


@app.get("/api/solicitudes")
def obtener_solicitudes():
    conn = conectar()
    filas = conn.execute("""
        SELECT s.id, s.titulo, s.estado, a.nombre AS area
        FROM solicitudes s
        INNER JOIN areas a ON s.area_id = a.id
        ORDER BY s.id DESC
    """).fetchall()
    conn.close()
    return [dict(fila) for fila in filas]


@app.post("/api/solicitudes")
def crear_solicitud(datos: NuevaSolicitud):
    conn = conectar()
    conn.execute(
        "INSERT INTO solicitudes (titulo, estado, area_id) VALUES (?, ?, ?)",
        (datos.titulo, datos.estado, datos.area_id),
    )
    conn.commit()
    conn.close()
    return {"mensaje": "Solicitud guardada"}


@app.delete("/api/solicitudes/{solicitud_id}")
def eliminar_solicitud(solicitud_id: int):
    conn = conectar()
    conn.execute("DELETE FROM solicitudes WHERE id = ?", (solicitud_id,))
    conn.commit()
    conn.close()
    return {"mensaje": "Solicitud eliminada"}