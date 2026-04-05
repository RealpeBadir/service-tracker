import aiosqlite
from pathlib import Path

DB_PATH = Path(__file__).parent / "tickets.db"


async def crear_tabla_tickets():
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS tickets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                fecha_hora TEXT NOT NULL,
                audio_path TEXT,
                transcripcion TEXT NOT NULL,
                resumen TEXT,
                categoria TEXT NOT NULL,
                regla_activada TEXT,
                confianza REAL NOT NULL,
                metodo TEXT NOT NULL,
                confirmado_por_usuario INTEGER DEFAULT 0,
                notas_adicionales TEXT
            )
        """)
        await db.commit()


async def guardar_ticket(
    fecha_hora: str,
    transcripcion: str,
    categoria: str,
    confianza: float,
    metodo: str,
    audio_path: str = None,
    resumen: str = None,
    regla_activada: str = None,
    confirmado_por_usuario: bool = False,
    notas_adicionales: str = None
) -> int:
    async with aiosqlite.connect(DB_PATH) as db:
        cursor = await db.execute("""
            INSERT INTO tickets (
                fecha_hora, audio_path, transcripcion, resumen,
                categoria, regla_activada, confianza, metodo,
                confirmado_por_usuario, notas_adicionales
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            fecha_hora, audio_path, transcripcion, resumen,
            categoria, regla_activada, confianza, metodo,
            int(confirmado_por_usuario), notas_adicionales
        ))
        await db.commit()
        return cursor.lastrowid


async def obtener_tickets(limite: int = 50) -> list:
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute("""
            SELECT * FROM tickets
            ORDER BY fecha_hora DESC
            LIMIT ?
        """, (limite,))
        rows = await cursor.fetchall()
        return [dict(row) for row in rows]