"""Inicio de sesión (HU11).  Responsable: Esteban Tenazoa."""

from src.utils.excepciones import CredencialesInvalidasError


class AuthController:

    def __init__(self, usuario_repo):
        self._usuarios = usuario_repo

    def iniciar_sesion(self, nombre_usuario, password):
        usuario = self._usuarios.buscar(nombre_usuario)
        if usuario is None or not usuario.validar_password(password):
            raise CredencialesInvalidasError("Usuario o contraseña incorrectos.")
        return usuario
