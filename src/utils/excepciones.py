"""Excepciones propias del sistema (S6: Manejo de Excepciones).

Responsable: Clark Rios.

Todas heredan de MusicMarketError, así las vistas pueden capturar
cualquier error del negocio con un solo `except MusicMarketError`.
"""


class MusicMarketError(Exception):
    """Error base del sistema Music Market."""


class DatoInvalidoError(MusicMarketError):
    """Un dato ingresado no cumple las reglas (precio, DNI, correo...)."""


class RegistroDuplicadoError(MusicMarketError):
    """Se intenta registrar algo cuya clave ya existe."""


class RegistroNoEncontradoError(MusicMarketError):
    """No existe el producto, cliente, venta o cuota buscado."""


class StockInsuficienteError(MusicMarketError):
    """No hay unidades suficientes para la venta."""


class CredencialesInvalidasError(MusicMarketError):
    """Usuario o contraseña incorrectos."""


class OperacionNoPermitidaError(MusicMarketError):
    """La operación viola una regla del negocio
    (p. ej. eliminar un producto con ventas o pagar una cuota ya pagada)."""
