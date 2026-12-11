"""Pantalla P04 – Clientes (HU03, HU09).  Responsable: Clark Rios."""

from src.models.cliente import Cliente
from src.utils.entradas import pedir_texto, pedir_validado
from src.utils.excepciones import MusicMarketError


class ClienteView:

    def __init__(self, cliente_controller):
        self._ctrl = cliente_controller

    def registrar(self):
        print("\n--- Registrar cliente ---")
        try:
            # Cada dato se vuelve a pedir hasta que sea válido.
            dni = pedir_validado("DNI: ", self._ctrl.verificar_dni_disponible)
            cliente = self._ctrl.registrar(
                dni,
                pedir_validado("Nombres: ", Cliente.validar_nombres),
                pedir_validado("Teléfono: ", Cliente.validar_telefono),
                pedir_validado("Correo: ", Cliente.validar_correo),
                pedir_validado("Dirección: ", Cliente.validar_direccion,
                               obligatorio=False))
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
                pedir_validado("Nuevo teléfono: ", Cliente.validar_telefono),
                pedir_validado("Nuevo correo: ", Cliente.validar_correo),
                pedir_validado("Nueva dirección: ", Cliente.validar_direccion,
                               obligatorio=False))
            print("Cliente actualizado.")
        except MusicMarketError as error:
            print(f"Error: {error}")
