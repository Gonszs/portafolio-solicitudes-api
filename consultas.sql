-- 1. Ver todas las solicitudes con el nombre de su área
SELECT s.id, s.titulo, s.estado, a.nombre AS area
FROM solicitudes s
INNER JOIN areas a ON s.area_id = a.id;

-- 2. Contar cuántas solicitudes tiene cada área
SELECT a.nombre AS area, COUNT(s.id) AS total
FROM areas a
LEFT JOIN solicitudes s ON s.area_id = a.id
GROUP BY a.nombre;

-- 3. Filtrar solo las solicitudes pendientes
SELECT id, titulo, estado
FROM solicitudes
WHERE estado = 'Pendiente';