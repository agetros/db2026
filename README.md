# Simulador de Cajero Automático - Banco UTALCA

Aplicación de consola escrita en Python que demuestra la conexión con PostgreSQL
y el inicio de sesión básico de clientes para un simulador de cajero automático.

## Requisitos

- Python 3.10 o superior
- Una instancia accesible de PostgreSQL
- Paquetes Python:
  - `psycopg[binary]`
  - `python-dotenv`

## Instalación

1. Clone o descargue el proyecto y entre en su directorio:

   ```bash
   cd proyecto_3
   ```

2. Cree y active un entorno virtual:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

3. Instale las dependencias:

   ```bash
   python -m pip install "psycopg[binary]" python-dotenv
   ```

4. Cree un archivo `.env` en la raíz del proyecto con la configuración de la base
   de datos:

   ```dotenv
   DB_HOST=localhost
   DB_PORT=5432
   DB_NAME=banco_utalca
   DB_USER=usuario
   DB_PASSWORD=contraseña
   ```

No confirme el archivo `.env` en un repositorio: contiene credenciales locales.

## Preparación de la base de datos

La autenticación consulta una tabla llamada `clientes` con las siguientes columnas:

| Columna | Uso |
| --- | --- |
| `id_cliente` | Identificador del cliente |
| `rut` | RUT utilizado para iniciar sesión |
| `nombre` | Nombre mostrado en la sesión |
| `pin_salt` | Campo reservado para almacenamiento seguro del PIN |
| `pin_hash` | Campo reservado para almacenamiento seguro del PIN |
| `activo` | Debe ser `TRUE` para permitir el acceso |

El proyecto no crea ni modifica automáticamente el esquema de PostgreSQL.

## Ejecución

Desde la raíz del proyecto, ejecute:

```bash
python main.py
```

La aplicación probará primero la conexión ejecutando `SELECT 1`. Después solicitará
el RUT y el PIN y mostrará el menú del cliente si encuentra una cuenta activa.

## Estructura del proyecto

```text
proyecto_3/
├── config.py              # Carga y valida la configuración de entorno
├── main.py                # Interfaz de consola y flujo principal
├── database/
│   └── connection.py       # Fábrica de conexiones PostgreSQL
└── services/
    └── atm.py              # Consultas y operaciones del cajero
```

## Comportamiento actual

- Valida que todas las variables de entorno requeridas estén definidas.
- Conecta a PostgreSQL usando filas representadas como diccionarios.
- Busca clientes activos por RUT mediante una consulta parametrizada.
- Oculta la entrada del PIN con `getpass`.
- Permite cerrar la sesión, pero las operaciones del menú aún no están implementadas.
- Reporta errores de PostgreSQL y configuración en la consola.
