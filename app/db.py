"""Servicios de acceso a datos y pool de conexiones.

Este módulo crea un pool de conexiones PostgreSQL (psycopg2) y expone una
clase `DatabaseService` con un método `execute` que simplifica consultas SQL
con retorno opcional de registros (uno o varios) usando `RealDictCursor`.
"""

import psycopg2
from psycopg2.extras import RealDictCursor
import psycopg2.pool
from .config import get_db_config, load_env_config

# Lazily initialize a global connection pool after env is loaded
_db_pool = None

def init_pool():
    """Inicializa el pool global de conexiones si no existe."""
    global _db_pool
    if _db_pool is None:
        cfg = get_db_config()
        _db_pool = psycopg2.pool.SimpleConnectionPool(1, 10, **cfg)

class DatabaseService:
    """Servicio simple para ejecutar consultas SQL sobre el pool global.

    Uso:
        db = DatabaseService(); db.execute("SELECT * FROM foo", fetch=True)
    """
    def __init__(self):
        init_pool()
        self.pool = _db_pool

    def execute(self, query, params=None, fetch=False, fetchone=False):
        """Ejecuta una consulta SQL y devuelve resultados opcionalmente.

        Args:
            query (str): SQL con placeholders %s.
            params (tuple|list|None): parámetros de la consulta.
            fetch (bool): si True, retorna `fetchall()`.
            fetchone (bool): si True, retorna `fetchone()`.
        Returns:
            list[dict] | dict | None: resultados según flags `fetch*`.
        """
        conn = self.pool.getconn()
        try:
            with conn.cursor(cursor_factory=RealDictCursor) as cur:
                cur.execute(query, params)
                result = None
                if fetch:
                    result = cur.fetchall()
                if fetchone:
                    result = cur.fetchone()
                conn.commit()
                return result
        finally:
            self.pool.putconn(conn)

# default instance and export pool for health checks if needed
_db_service = None

def get_db():
    """Retorna una instancia singleton de `DatabaseService`."""
    global _db_service
    if _db_service is None:
        _db_service = DatabaseService()
    return _db_service

def get_pool():
    """Devuelve el pool global de conexiones (inicializándolo si es necesario)."""
    init_pool()
    return _db_pool
