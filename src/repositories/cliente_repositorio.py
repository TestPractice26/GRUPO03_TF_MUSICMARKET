"""Responsable: Clark Rios."""

from src.models.cliente import Cliente
from src.repositories.repositorio import Repositorio


class ClienteRepositorio(Repositorio):

    archivo = "clientes"

    def _a_objeto(self, fila):
        return Cliente(fila["dni"], fila["nombres"], fila["telefono"],
                       fila["correo"], fila["direccion"])

    def _a_fila(self, c):
        return {"dni": c.dni, "nombres": c.nombres, "telefono": c.telefono,
                "correo": c.correo, "direccion": c.direccion}

    def clave(self, cliente):
        return cliente.dni
