import numpy as np
import pandas as pd
from colorama import Fore, init


init(autoreset=True)
notas_guardadas = []


def registrar_nota():
    nombre_materia = input("Materia: ").strip()
    try:
        calificacion = float(input("Nota de 0 a 5: "))
    except ValueError:
        print(Fore.RED + "Escribe un numero valido.")
        return

    if calificacion < 0 or calificacion > 5:
        print(Fore.RED + "La nota debe estar entre 0 y 5.")
        return

    notas_guardadas.append({"materia": nombre_materia, "nota": calificacion})
    print(Fore.GREEN + "Nota guardada.")


def ver_notas():
    if notas_guardadas:
        print(pd.DataFrame(notas_guardadas).to_string(index=False))
    else:
        print(Fore.YELLOW + "No hay notas guardadas.")


def ver_promedio():
    if notas_guardadas:
        calificaciones = []
        for nota_registrada in notas_guardadas:
            calificaciones.append(nota_registrada["nota"])
        promedio_notas = np.mean(calificaciones)
        print(Fore.CYAN + f"Promedio: {promedio_notas:.2f}")
    else:
        print(Fore.YELLOW + "Primero registra una nota.")


while True:
    print(Fore.YELLOW + "\n=== Notas del estudiante ===")
    print("1. Registrar nota")
    print("2. Ver notas")
    print("3. Ver promedio")
    print("4. Salir")
    opcion_menu = input("Elige una opcion: ").strip()

    if opcion_menu == "1":
        registrar_nota()
    elif opcion_menu == "2":
        ver_notas()
    elif opcion_menu == "3":
        ver_promedio()
    elif opcion_menu == "4":
        print(Fore.GREEN + "Hasta luego.")
        break
    else:
        print(Fore.RED + "Opcion no valida.")