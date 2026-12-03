from getpass import getpass

import psycopg

from database.connection import get_connection
from services import atm


def iniciar_sesion():
    """Solicita las credenciales y devuelve el cliente autenticado, si existe."""
    # Cabecera de la interfaz de línea de comandos.
    print("\n" + "=" * 42)
    print("             BANCO UTALCA")
    print("    SIMULADOR DE CAJERO AUTOMÁTICO")
    print("=" * 42)

    # getpass impide que el PIN se muestre mientras el usuario lo escribe.
    rut = input("Ingrese RUT: ").strip()
    pin = getpass("Ingrese PIN: ")
    if not rut or not pin:
        print("Debe ingresar RUT y PIN")
        return None
    return atm.authenticate(rut, pin)


def mostrar_menu():
    """Muestra las operaciones disponibles durante una sesión activa."""
    print("\n" + "=" * 42)
    print("             BANCO UTALCA")
    print("    SIMULADOR DE CAJERO AUTOMÁTICO")
    print("=" * 42)
    print("1. Consultar saldo")
    print("2. Realizar giro")
    print("3. Realizar depósito")
    print("4. Realizar transferencia")
    print("5. Últimos movimientos")
    print("0. Cerrar sesión")
    print("=" * 42)


def sesion_cliente(cliente):
    """Mantiene abierta la sesión del cliente y procesa las opciones elegidas."""
    print(f"\nBienvenido/a, {cliente['nombre']}")
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "0":
            print("Sesión cerrada.")
            break


def main():
    """Punto de entrada: verifica PostgreSQL y administra el ciclo de sesiones."""
    try:
        # Una consulta mínima permite comprobar que la conexión funciona.
        with get_connection() as conn:
            conn.execute("SELECT 1")
        print("Conexión con PostgreSQL establecida")
        while True:
            cliente = iniciar_sesion()
            if cliente is None:
                print("RUT o PIN incorrecto")
                continuar = input("¿Desea intentar nuevamente? (s/n) ").lower()
                if continuar != "s":
                    break
                continue
            sesion_cliente(cliente)
        print("\nMuchas gracias por utilizar el simulador")
    except (psycopg.Error, RuntimeError) as error:
        print("Hubo un error al ejecutar la aplicación")
        print(f"Detalle: {error}")


if __name__ == "__main__":
    main()
