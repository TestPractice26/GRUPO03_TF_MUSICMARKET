"""Gestión de clientes (HU03, HU09). Responsable: Clark Rios."""

from src.models.cliente import Cliente
from src.utils.excepciones import DatoInvalidoError, RegistroDuplicadoError


class ClienteController:

    def __init__(self, cliente_repo):
        self._clientes = cliente_repo

    def verificar_dni_disponible(self, dni):
        """Valida el DNI apenas se escribe: formato y que no esté registrado."""
        if len(dni) != 8 or not dni.isdigit():
            raise DatoInvalidoError("El DNI debe tener 8 dígitos.")
        if self._clientes.buscar(dni) is not None:
            raise RegistroDuplicadoError(f"Ya existe un cliente con DNI {dni}.")

    def registrar(self, dni, nombres, telefono, correo, direccion):
        cliente = Cliente(dni, nombres, telefono, correo, direccion)
        self._clientes.agregar(cliente)  # lanza error si el DNI existe
        return cliente

    def listar(self):
        return sorted(self._clientes.listar(), key=lambda c: c.nombres)

    def obtener(self, dni):
        return self._clientes.obtener(dni)

    def actualizar_contacto(self, dni, telefono, correo, direccion):
        cliente = self.obtener(dni)
        cliente.actualizar_contacto(telefono, correo, direccion)
        self._clientes.guardar()
        return cliente