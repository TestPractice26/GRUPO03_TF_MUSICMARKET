"""Usuarios del sistema y sus roles (HU11).

Responsable: Esteban Tenazoa.

Conceptos: clase abstracta (S4), herencia y polimorfismo (S3)
y patrón de diseño Factory (UsuarioFactory).
"""

import hashlib
from abc import ABC, abstractmethod

from src.utils.excepciones import DatoInvalidoError


class Permiso:
    """Nombres de las operaciones que se pueden autorizar."""

    REGISTRAR_PRODUCTO = "registrar_producto"
    BUSCAR_PRODUCTO = "buscar_producto"
    MODIFICAR_PRODUCTO = "modificar_producto"
    ELIMINAR_PRODUCTO = "eliminar_producto"
    ALERTA_STOCK = "alerta_stock"
    REGISTRAR_CLIENTE = "registrar_cliente"
    ACTUALIZAR_CLIENTE = "actualizar_cliente"
    VENTA_CONTADO = "venta_contado"
    VENTA_FINANCIADA = "venta_financiada"
    REGISTRAR_PAGO = "registrar_pago"
    CONSULTAR_FINANCIAMIENTO = "consultar_financiamiento"
    HISTORIAL_VENTAS = "historial_ventas"
    REPORTES = "reportes"

    @classmethod
    def todos(cls):
        return {valor for nombre, valor in vars(cls).items()
                if nombre.isupper()}


class Usuario(ABC):
    """Usuario genérico. Cada rol define qué puede hacer."""

    def __init__(self, nombre_usuario, password, cifrada=False):
        """`cifrada=True` indica que `password` ya viene como hash
        (por ejemplo, al leerlo del CSV)."""
        if not nombre_usuario or not password:
            raise DatoInvalidoError("Usuario y contraseña son obligatorios.")
        self.nombre_usuario = nombre_usuario
        # Atributo privado (encapsulamiento). Nunca se guarda la contraseña
        # en texto plano, solo su hash SHA-256.
        self.__password_hash = password if cifrada else self.cifrar(password)

    @staticmethod
    def cifrar(password):
        return hashlib.sha256(password.encode("utf-8")).hexdigest()

    def validar_password(self, password):
        return self.__password_hash == self.cifrar(password)

    @property
    def password_hash(self):
        return self.__password_hash

    @property
    @abstractmethod
    def rol(self):
        """Nombre del rol: 'Administrador', 'Vendedor' o 'Cajero'."""

    @abstractmethod
    def permisos(self):
        """Conjunto de permisos del rol."""

    def puede(self, permiso):
        # Polimorfismo: el resultado depende de la subclase.
        return permiso in self.permisos()

    def __str__(self):
        return f"{self.nombre_usuario} ({self.rol})"


class Administrador(Usuario):

    @property
    def rol(self):
        return "Administrador"

    def permisos(self):
        return Permiso.todos()


class Vendedor(Usuario):

    @property
    def rol(self):
        return "Vendedor"

    def permisos(self):
        return {
            Permiso.REGISTRAR_PRODUCTO,
            Permiso.BUSCAR_PRODUCTO,
            Permiso.REGISTRAR_CLIENTE,
            Permiso.VENTA_CONTADO,
            Permiso.VENTA_FINANCIADA,
        }


class Cajero(Usuario):

    @property
    def rol(self):
        return "Cajero"

    def permisos(self):
        return {Permiso.REGISTRAR_PAGO}


class UsuarioFactory:
    """Patrón Factory: crea el tipo de usuario correcto según el rol."""

    _roles = {
        "Administrador": Administrador,
        "Vendedor": Vendedor,
        "Cajero": Cajero,
    }

    @classmethod
    def crear(cls, rol, nombre_usuario, password, cifrada=False):
        clase = cls._roles.get(rol)
        if clase is None:
            raise DatoInvalidoError(f"Rol desconocido: {rol}")
        return clase(nombre_usuario, password, cifrada)
