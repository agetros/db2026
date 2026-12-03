import os

from dotenv import load_dotenv

# Carga las variables definidas en el archivo .env del directorio del proyecto.
# Las variables ya exportadas en el entorno tienen prioridad en python-dotenv.
load_dotenv()


def database_config():
    """Construye y valida la configuración necesaria para conectar a PostgreSQL."""
    # Lista de claves obligatorias para evitar iniciar la aplicación con datos incompletos.
    required = ("DB_HOST", "DB_PORT", "DB_NAME", "DB_USER", "DB_PASSWORD")
    missing = [key for key in required if not os.getenv(key)]
    if missing:
        raise RuntimeError(
            "Faltan variables de entorno: "
            + ", ".join(missing)
            + ". Copia .env.example a .env y completa la configuración."
        )

    # Los nombres corresponden a los parámetros aceptados por psycopg.connect().
    return {
        "host": os.getenv("DB_HOST"),
        "port": os.getenv("DB_PORT"),
        "user": os.getenv("DB_USER"),
        "password": os.getenv("DB_PASSWORD"),
        "dbname": os.getenv("DB_NAME"),
    }
