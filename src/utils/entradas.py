"""Funciones para leer datos por teclado de forma segura.

Responsable: Carlos Cruz.
"""


def pedir_texto(mensaje, obligatorio=True):
    while True:
        valor = input(mensaje).strip()
        if valor or not obligatorio:
            return valor
        print("El campo no puede estar vacío.")


def pedir_entero(mensaje, minimo=0):
    while True:
        try:
            valor = int(input(mensaje))
        except ValueError:
            print("Ingresa un número entero válido.")
            continue
        if valor >= minimo:
            return valor
        print(f"El valor mínimo permitido es {minimo}.")


def pedir_decimal(mensaje, minimo=0.0):
    while True:
        try:
            valor = float(input(mensaje))
        except ValueError:
            print("Ingresa un número válido.")
            continue
        if valor >= minimo:
            return valor
        print(f"El valor mínimo permitido es {minimo}.")


def confirmar(mensaje):
    return input(f"{mensaje} (s/n): ").strip().lower() == "s"


def pausar():
    input("\nPresiona Enter para continuar...")
