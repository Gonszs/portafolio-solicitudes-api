PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS areas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS solicitudes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL,
    estado TEXT NOT NULL DEFAULT 'Pendiente',
    area_id INTEGER NOT NULL,
    FOREIGN KEY (area_id) REFERENCES areas(id)
);

INSERT INTO areas (id, nombre) VALUES
(1, 'Tecnología'),
(2, 'Operaciones'),
(3, 'Finanzas');

INSERT INTO solicitudes (titulo, estado, area_id) VALUES
('Error en reporte mensual', 'Pendiente', 3),
('Solicitud de acceso a base de datos', 'En Proceso', 2),
('Actualización de servidor de pruebas', 'Resuelta', 1);