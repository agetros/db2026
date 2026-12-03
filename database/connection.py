import psycopg
from psycopg.rows import dict_row

from config import database_config


def get_connection():
    """Crea una conexión PostgreSQL y devuelve filas como diccionarios.

    La clase resultante implementa el protocolo de contexto; al usar
    ``with get_connection() as conn`` se cierran automáticamente los recursos.
    """
    return psycopg.connect(**database_config(), row_factory=dict_row)
