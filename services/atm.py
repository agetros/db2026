from database.connection import get_connection


def authenticate(rut, pin):
    """Busca un cliente activo por RUT.

    Se utiliza una consulta parametrizada para evitar interpolar directamente
    el RUT ingresado por el usuario. Actualmente devuelve los datos básicos
    del cliente después de encontrarlo.
    """
    with get_connection() as conn:
        cliente = conn.execute(
            """
            SELECT
                id_cliente,
                rut,
                nombre,
                pin_salt,
                pin_hash
            FROM clientes
            WHERE rut = %s
            AND activo = TRUE
            """,
            (rut,),
        ).fetchone()
        if cliente is None:
            return None
        return {
            "id_cliente": cliente["id_cliente"],
            "nombre": cliente["nombre"],
            "rut": cliente["rut"],
        }
