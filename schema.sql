CREATE TABLE IF NOT EXISTS tareas(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL,
    descripcion TEXT,
    estado TEXT DEFAULT 'pendiente',
    fecha_limite DATE,
    creada_en DATETIME DEFAULT CURRENT_TIMESTAMP
);