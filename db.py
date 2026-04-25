"""
Manejo de Base de Datos SQLite para SARIIS
"""
import sqlite3
import os
from pathlib import Path

DB_PATH = Path(__file__).parent / "sariis.db"


def get_db():
    """Retorna conexión a la BD"""
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Inicializa la base de datos con las tablas"""
    conn = get_db()
    cursor = conn.cursor()

    # Tabla de usuarios/estudiantes
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            numero_control TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            nombre TEXT NOT NULL,
            roles TEXT NOT NULL,
            correo_institucional TEXT UNIQUE,
            carrera TEXT,
            activo BOOLEAN DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Tabla de reportes
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reportes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            titulo TEXT NOT NULL,
            area TEXT,
            edificio TEXT,
            descripcion TEXT,
            estado TEXT DEFAULT 'Pendiente',
            fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    # Insertar datos de prueba si no existen
    cursor.execute("SELECT COUNT(*) FROM users")
    if cursor.fetchone()[0] == 0:
        test_users = [
            ("22230726", "22230726", "ROBERTO DE JESÚS HERNÁNDEZ STOREY", "Estudiante", "L22230726@minatitlan.tecnm.mx", "Ingeniería en Sistemas Computacionales (En Línea)"),
            ("22230719", "22230719", "YATZIRI JIMENEZ VALDÉS", "Estudiante", "L22230719@minatitlan.tecnm.mx", "Ingeniería en Sistemas Computacionales (En Línea)"),
            ("22230654", "22230654", "CARLOS RAFAEL MARTINEZ HERNANDEZ", "Estudiante", "L22230654@minatitlan.tecnm.mx", "Ingeniería en Sistemas Computacionales (En Línea)"),
            ("111111", "pass123", "Carlos Admin", "admin", None, None),
            ("654321", "pass123", "María Docente", "docente", None, None),
            ("222222", "pass123", "Pedro Técnico", "tecnico", None, None),
        ]
        for num_control, pwd, nombre, rol, correo, carrera in test_users:
            cursor.execute(
                "INSERT INTO users (numero_control, password, nombre, roles, correo_institucional, carrera) VALUES (?, ?, ?, ?, ?, ?)",
                (num_control, pwd, nombre, rol, correo, carrera),
            )

        # Insertar reportes de prueba si no existen
        cursor.execute("SELECT COUNT(*) FROM reportes")
        if cursor.fetchone()[0] == 0:
            test_reportes = [
                (1, "Puerta del salón 205 rota", "Infraestructura", "Edificio A", "La puerta no cierra correctamente"),
                (1, "Aire acondicionado no funciona", "Aire Acondicionado", "Edificio B", "Hace mucho calor en el salón 101"),
                (2, "Computadora del laboratorio no enciende", "Equipo de Cómputo", "Edificio C", "La PC número 5 no responde"),
            ]
            for user_id, titulo, area, edificio, descripcion in test_reportes:
                cursor.execute(
                    "INSERT INTO reportes (user_id, titulo, area, edificio, descripcion) VALUES (?, ?, ?, ?, ?)",
                    (user_id, titulo, area, edificio, descripcion),
                )

    # Asegurar usuario administrador solicitado (siempre disponible)
    cursor.execute(
        "SELECT id FROM users WHERE numero_control = ?",
        ("Administrador",),
    )
    admin_user = cursor.fetchone()
    if admin_user:
        cursor.execute(
            """UPDATE users
               SET password = ?, nombre = ?, roles = ?, activo = 1
               WHERE numero_control = ?""",
            ("12345", "Administrador", "admin", "Administrador"),
        )
    else:
        cursor.execute(
            """INSERT INTO users (numero_control, password, nombre, roles, correo_institucional, carrera, activo)
               VALUES (?, ?, ?, ?, ?, ?, 1)""",
            ("Administrador", "12345", "Administrador", "admin", None, None),
        )

    conn.commit()
    conn.close()


def get_user_by_numero_control(numero_control: str):
    """Obtiene un usuario por número de control"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM users WHERE numero_control = ? AND activo = 1",
        (numero_control,),
    )
    user = cursor.fetchone()
    conn.close()
    return dict(user) if user else None


def verify_login(numero_control: str, password: str):
    """Verifica credenciales de login"""
    user = get_user_by_numero_control(numero_control)
    if user and user["password"] == password:
        return user
    return None


def crear_reporte(user_id: int, titulo: str, area: str = None, edificio: str = None, descripcion: str = None):
    """Crea un nuevo reporte"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        """INSERT INTO reportes (user_id, titulo, area, edificio, descripcion) 
           VALUES (?, ?, ?, ?, ?)""",
        (user_id, titulo, area, edificio, descripcion),
    )
    conn.commit()
    reporte_id = cursor.lastrowid
    conn.close()
    return reporte_id


def obtener_reportes_usuario(user_id: int):
    """Obtiene todos los reportes de un usuario"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        """SELECT * FROM reportes WHERE user_id = ? ORDER BY fecha_creacion DESC""",
        (user_id,),
    )
    reportes = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return reportes


def obtener_analiticas_admin(
    year: int | None = None,
    month: int | None = None,
    month_start: int | None = None,
    month_end: int | None = None,
):
    """Obtiene métricas globales para el panel de analíticas (admin) filtradas por año/mes o por rango de meses."""
    conn = get_db()
    cursor = conn.cursor()

    where = []
    params: list[str] = []
    if year is not None:
        where.append("strftime('%Y', fecha_creacion, 'localtime') = ?")
        params.append(str(year))
    if month is not None:
        where.append("strftime('%m', fecha_creacion, 'localtime') = ?")
        params.append(f"{month:02d}")
    elif month_start is not None and month_end is not None:
        where.append("CAST(strftime('%m', fecha_creacion, 'localtime') AS INTEGER) BETWEEN ? AND ?")
        params.append(str(int(month_start)))
        params.append(str(int(month_end)))
    where_sql = f"WHERE {' AND '.join(where)}" if where else ""

    cursor.execute(f"SELECT COUNT(*) AS total FROM reportes {where_sql}", params)
    total = int(cursor.fetchone()["total"])

    cursor.execute(
        f"SELECT COUNT(*) AS activos FROM reportes {where_sql} " + ("AND " if where_sql else "WHERE ") + "estado != 'Resuelto'",
        params,
    )
    activos = int(cursor.fetchone()["activos"])

    cursor.execute(
        f"SELECT COUNT(*) AS hoy FROM reportes {where_sql} "
        + ("AND " if where_sql else "WHERE ")
        + "date(fecha_creacion, 'localtime') = date('now', 'localtime')",
        params,
    )
    nuevos_hoy = int(cursor.fetchone()["hoy"])

    cursor.execute(
        f"SELECT COUNT(*) AS resueltos FROM reportes {where_sql} " + ("AND " if where_sql else "WHERE ") + "estado = 'Resuelto'",
        params,
    )
    resueltos = int(cursor.fetchone()["resueltos"])

    cursor.execute(
        f"SELECT estado, COUNT(*) AS cantidad FROM reportes {where_sql} GROUP BY estado ORDER BY cantidad DESC",
        params,
    )
    por_estado = [{"estado": row["estado"], "cantidad": int(row["cantidad"])} for row in cursor.fetchall()]

    cursor.execute(
        f"""
        SELECT COALESCE(area, 'Sin área') AS nombre, COUNT(*) AS cantidad
        FROM reportes
        {where_sql}
        GROUP BY COALESCE(area, 'Sin área')
        ORDER BY cantidad DESC
        LIMIT 4
        """,
        params,
    )
    top_areas = [{"nombre": row["nombre"], "cantidad": int(row["cantidad"])} for row in cursor.fetchall()]

    cursor.execute(
        f"""
        SELECT COALESCE(edificio, 'Sin edificio') AS nombre, COUNT(*) AS cantidad
        FROM reportes
        {where_sql}
        GROUP BY COALESCE(edificio, 'Sin edificio')
        ORDER BY cantidad DESC
        LIMIT 6
        """,
        params,
    )
    top_edificios = [{"nombre": row["nombre"], "cantidad": int(row["cantidad"])} for row in cursor.fetchall()]

    cursor.execute(
        f"""
        SELECT id, titulo, area, edificio, estado, fecha_creacion
        FROM reportes
        {where_sql}
        ORDER BY fecha_creacion DESC
        LIMIT 6
        """,
        params,
    )
    recientes = []
    for row in cursor.fetchall():
        recientes.append(
            {
                "id": int(row["id"]),
                "titulo": row["titulo"],
                "area": row["area"],
                "edificio": row["edificio"],
                "estado": row["estado"],
                "fecha_creacion": row["fecha_creacion"],
            }
        )

    conn.close()
    return {
        "total_reportes": total,
        "activos": activos,
        "nuevos_hoy": nuevos_hoy,
        "resueltos": resueltos,
        "por_estado": por_estado,
        "top_areas": top_areas,
        "top_edificios": top_edificios,
        "recientes": recientes,
    }


def obtener_reportes_creados_por_buckets(
    year: int | None = None,
    month: int | None = None,
    month_start: int | None = None,
    month_end: int | None = None,
):
    """
    Devuelve todos los reportes agrupados por antigüedad (días):
    - hoy (0)
    - ayer (1)
    - semana_pasada (2-7)
    - mes_pasado (8-30)
    - anteriores (31+)
    """
    conn = get_db()
    cursor = conn.cursor()

    where = []
    params: list[str] = []
    if year is not None:
        where.append("strftime('%Y', fecha_creacion, 'localtime') = ?")
        params.append(str(year))
    if month is not None:
        where.append("strftime('%m', fecha_creacion, 'localtime') = ?")
        params.append(f"{month:02d}")
    elif month_start is not None and month_end is not None:
        where.append("CAST(strftime('%m', fecha_creacion, 'localtime') AS INTEGER) BETWEEN ? AND ?")
        params.append(str(int(month_start)))
        params.append(str(int(month_end)))
    where_sql = f"WHERE {' AND '.join(where)}" if where else ""

    cursor.execute(
        f"""
        SELECT
          id, titulo, area, edificio, estado, fecha_creacion,
          CAST(julianday(date('now','localtime')) - julianday(date(fecha_creacion,'localtime')) AS INTEGER) AS age_days
        FROM reportes
        {where_sql}
        ORDER BY fecha_creacion DESC
        """,
        params,
    )

    buckets = {
        "hoy": [],
        "ayer": [],
        "semana_pasada": [],
        "mes_pasado": [],
        "anteriores": [],
    }

    for row in cursor.fetchall():
        age = int(row["age_days"]) if row["age_days"] is not None else 0
        item = {
            "id": int(row["id"]),
            "titulo": row["titulo"],
            "area": row["area"],
            "edificio": row["edificio"],
            "estado": row["estado"],
            "fecha_creacion": row["fecha_creacion"],
            "age_days": age,
        }

        if age <= 0:
            buckets["hoy"].append(item)
        elif age == 1:
            buckets["ayer"].append(item)
        elif 2 <= age <= 7:
            buckets["semana_pasada"].append(item)
        elif 8 <= age <= 30:
            buckets["mes_pasado"].append(item)
        else:
            buckets["anteriores"].append(item)

    conn.close()
    return buckets


ESTADOS_REPORTE_VALIDOS = frozenset({"Pendiente", "En Proceso", "Resuelto"})


def obtener_todos_reportes_admin():
    """Lista todos los reportes del sistema con datos del usuario que los creó (admin)."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT
            r.id,
            r.user_id,
            r.titulo,
            r.area,
            r.edificio,
            r.descripcion,
            r.estado,
            r.fecha_creacion,
            u.nombre AS reportante_nombre,
            u.numero_control AS reportante_control
        FROM reportes r
        INNER JOIN users u ON u.id = r.user_id
        ORDER BY r.fecha_creacion DESC
        """
    )
    rows = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return rows


def actualizar_estado_reporte(reporte_id: int, estado: str) -> bool:
    """Actualiza el estado de un reporte. Devuelve True si existía y se actualizó."""
    if estado not in ESTADOS_REPORTE_VALIDOS:
        return False
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE reportes SET estado = ? WHERE id = ?",
        (estado, reporte_id),
    )
    conn.commit()
    ok = cursor.rowcount > 0
    conn.close()
    return ok


if __name__ == "__main__":
    init_db()
    print("BD inicializada correctamente")
