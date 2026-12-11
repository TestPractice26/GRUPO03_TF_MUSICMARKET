"""Pantalla P04 – Clientes (HU03, HU09).  Responsable: Clark Rios."""

from src.utils.entradas import pedir_texto
from src.utils.excepciones import MusicMarketError


class ClienteView:

    def __init__(self, cliente_controller):
        self._ctrl = cliente_controller

    def registrar(self):
        print("\n--- Registrar cliente ---")
        try:
            dni = pedir_texto("DNI: ")
            self._ctrl.verificar_dni_disponible(dni)  # avisa antes de pedir lo demás
            cliente = self._ctrl.registrar(
                dni,
                pedir_texto("Nombres: "),
                pedir_texto("Teléfono: "),
                pedir_texto("Correo: "),
                pedir_texto("Dirección: ", obligatorio=False))
            print(f"Cliente registrado: {cliente}")
        except MusicMarketError as error:
            print(f"Error: {error}")

    def listar(self):
        print("\n--- Clientes registrados ---")
        clientes = self._ctrl.listar()
        for c in clientes:
            print(c)
        if not clientes:
            print("No hay clientes registrados.")

    def actualizar(self):
        print("\n--- Actualizar cliente ---")
        try:
            cliente = self._ctrl.obtener(pedir_texto("DNI del cliente: "))
            print(cliente)
            self._ctrl.actualizar_contacto(
                cliente.dni,
                pedir_texto("Nuevo teléfono: "),
                pedir_texto("Nuevo correo: "),
                pedir_texto("Nueva dirección: ", obligatorio=False))
            print("Cliente actualizado.")
        except MusicMarketError as error:
            print(f"Error: {error}")