"""Pantalla P01 – Inicio de sesión.  Responsable: Esteban Tenazoa."""

from getpass import getpass

from src.utils.entradas import pedir_texto
from src.utils.excepciones import CredencialesInvalidasError


class LoginView:

    INTENTOS = 3

    def __init__(self, auth_controller):
        self._auth = auth_controller

    def mostrar(self):
        """Devuelve el usuario que inició sesión, o None si se sale."""
        print("\n========== MUSIC MARKET ==========")
        for intento in range(1, self.INTENTOS + 1):
            usuario = pedir_texto("Usuario (Enter para salir): ", obligatorio=False)
            if not usuario:
                return None
            password = getpass("Contraseña: ")  # no se muestra al escribir
            try:
                sesion = self._auth.iniciar_sesion(usuario, password)
                print(f"Bienvenido {sesion}")
                return sesion
            except CredencialesInvalidasError as error:
                print(f"{error} Intento {intento} de {self.INTENTOS}.")
        print("Demasiados intentos fallidos.")
        return None
