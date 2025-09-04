# Sistema de Préstamos de Equipos

import datetime
from colorama import init, Fore, Style


init(autoreset=True)

# ------------------------------
# Datos iniciales
# ------------------------------
CATEGORIAS = ("Portátil", "Proyector", "Tablet", "Accesorio")
ESTADOS = ("disponible", "prestado")

equipos = {
    "Portátil HP": {"estado": ESTADOS[0], "categoria": CATEGORIAS[0], "prestamos": []},
    "Proyector Epson": {"estado": ESTADOS[0], "categoria": CATEGORIAS[1], "prestamos": []},
    "Tablet Samsung": {"estado": ESTADOS[0], "categoria": CATEGORIAS[2], "prestamos": []},
}

# ------------------------------
# Funciones
# ------------------------------

def mostrar_equipos(filtrar_categoria=None):
    """Muestra los equipos registrados, opcionalmente filtrados por categoría."""
    print(Fore.CYAN + "\n--- Inventario de Equipos ---")
    for nombre, datos in equipos.items():
        if filtrar_categoria and datos["categoria"] != filtrar_categoria:
            continue
        estado_color = Fore.GREEN if datos["estado"] == ESTADOS[0] else Fore.RED
        print(f"{Fore.YELLOW}- {nombre} | Categoría: {datos['categoria']} | Estado: {estado_color}{datos['estado']}")
    print(Style.RESET_ALL + "------------------------------")


def registrar_prestamo():
    """Registra un nuevo préstamo."""
    mostrar_equipos()
    equipo = input("\nIngrese el nombre exacto del equipo a prestar: ")

    if equipo not in equipos:
        print(Fore.RED + " El equipo no existe.")
        return

    if equipos[equipo]["estado"] == ESTADOS[1]:
        print(Fore.RED + " El equipo ya está prestado.")
        return

    usuario = input("Ingrese el nombre del usuario: ")
    fecha = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    prestamo = (usuario, fecha)
    equipos[equipo]["prestamos"].append(prestamo)
    equipos[equipo]["estado"] = ESTADOS[1]

    print(Fore.GREEN + f" Préstamo registrado: {equipo} → {usuario} ({fecha})")


def devolver_equipo():
    """Marca un equipo como devuelto."""
    mostrar_equipos()
    equipo = input("\nIngrese el nombre exacto del equipo a devolver: ")

    if equipo not in equipos:
        print(Fore.RED + " El equipo no existe.")
        return

    if equipos[equipo]["estado"] == ESTADOS[0]:
        print(Fore.YELLOW + " El equipo ya estaba disponible.")
        return

    equipos[equipo]["estado"] = ESTADOS[0]
    print(Fore.GREEN + f" {equipo} ha sido devuelto y ahora está disponible.")


def ver_historial():
    """Muestra el historial de préstamos ordenado cronológicamente."""
    print(Fore.CYAN + "\n--- Historial de Préstamos ---")
    for nombre, datos in equipos.items():
        print(Fore.YELLOW + f"\nEquipo: {nombre}")
        if datos["prestamos"]:
            for prestamo in sorted(datos["prestamos"], key=lambda x: x[1]):
                print(f"  - Usuario: {prestamo[0]} | Fecha: {prestamo[1]}")
        else:
            print("  (Sin préstamos registrados)")
    print(Style.RESET_ALL + "------------------------------")


def agregar_equipo():
    """Agrega un nuevo equipo al inventario."""
    nombre = input("\nIngrese el nombre del nuevo equipo: ")

    if nombre in equipos:
        print(Fore.RED + " Ese equipo ya está registrado.")
        return

    print("Categorías disponibles:")
    for i, cat in enumerate(CATEGORIAS, 1):
        print(f"{i}. {cat}")

    try:
        opcion = int(input("Seleccione la categoría (número): "))
        categoria = CATEGORIAS[opcion - 1]
    except (ValueError, IndexError):
        print(Fore.RED + " Opción inválida. Se asignará 'Accesorio'.")
        categoria = CATEGORIAS[-1]

    equipos[nombre] = {"estado": ESTADOS[0], "categoria": categoria, "prestamos": []}
    print(Fore.GREEN + f" Equipo '{nombre}' agregado exitosamente.")


def buscar_por_categoria():
    """Permite buscar equipos por categoría."""
    print("\nCategorías disponibles:")
    for i, cat in enumerate(CATEGORIAS, 1):
        print(f"{i}. {cat}")

    try:
        opcion = int(input("Seleccione la categoría (número): "))
        categoria = CATEGORIAS[opcion - 1]
        mostrar_equipos(filtrar_categoria=categoria)
    except (ValueError, IndexError):
        print(Fore.RED + " Categoría inválida.")


def menu():
    """Menú principal."""
    while True:
        print(Fore.MAGENTA + "\n===== Sistema de Préstamos de Equipos =====")
        print("1. Ver equipos disponibles")
        print("2. Registrar préstamo")
        print("3. Devolver equipo")
        print("4. Ver historial de préstamos")
        print("5. Agregar nuevo equipo")
        print("6. Buscar equipos por categoría")
        print("7. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            mostrar_equipos()
        elif opcion == "2":
            registrar_prestamo()
        elif opcion == "3":
            devolver_equipo()
        elif opcion == "4":
            ver_historial()
        elif opcion == "5":
            agregar_equipo()
        elif opcion == "6":
            buscar_por_categoria()
        elif opcion == "7":
            print(Fore.CYAN + " Saliendo del sistema. ¡Hasta pronto!")
            break
        else:
            print(Fore.RED + " Opción inválida.")

# ------------------------------
# Programa principal
# ------------------------------
if __name__ == "__main__":
    menu()
