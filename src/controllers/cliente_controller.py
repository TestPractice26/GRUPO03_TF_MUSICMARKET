"""Gestión de clientes (HU03, HU09).  Responsable: Clark Rios."""

from src.models.cliente import Cliente


class ClienteController:

    def __init__(self, cliente_repo):
        self._clientes = cliente_repo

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
