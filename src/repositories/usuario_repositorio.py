"""Responsable: Esteban Tenazoa."""

from src.config import USUARIOS_INICIALES
from src.models.usuario import UsuarioFactory
from src.repositories.repositorio import Repositorio


class UsuarioRepositorio(Repositorio):

    archivo = "usuarios"

    def __init__(self):
        super().__init__()
        if not self._elementos:  # primer uso: crea los usuarios de prueba
            for datos in USUARIOS_INICIALES:
                self._elementos.append(UsuarioFactory.crear(
                    datos["rol"], datos["usuario"], datos["password"]))
            self.guardar()

    def _a_objeto(self, fila):
        # En el CSV solo está el hash de la contraseña.
        return UsuarioFactory.crear(fila["rol"], fila["usuario"],
                                    fila["password_hash"], cifrada=True)

    def _a_fila(self, usuario):
        return {"usuario": usuario.nombre_usuario,
                "password_hash": usuario.password_hash,
                "rol": usuario.rol}

    def clave(self, usuario):
        return usuario.nombre_usuario
