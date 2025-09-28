"""Carga y exposición de configuraciones de la aplicación.

Este módulo centraliza la lectura de variables de entorno mediante `.env` y
provee funciones para obtener la configuración de base de datos.
"""

import os
from dotenv import load_dotenv

# Load .env once from app startup
_env_loaded = False

def load_env_config():
    """Carga variables desde `.env` solo una vez por proceso."""
    global _env_loaded
    if not _env_loaded:
        load_dotenv()
        _env_loaded = True

def get_db_config():
    """Return DB config using current environment variables."""
    load_env_config()
    return {
        'host': os.getenv('DB_HOST', 'localhost'),
        'database': os.getenv('DB_NAME', 'soa_database'),
        'user': os.getenv('DB_USER', 'postgres'),
        'password': os.getenv('DB_PASSWORD', 'password'),
        'port': os.getenv('DB_PORT', '5432')
    }
