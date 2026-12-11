"""Pruebas de usuarios y login.  Responsable: Esteban Tenazoa."""

import unittest

from src.models.usuario import (Administrador, Cajero, Permiso,
                                UsuarioFactory, Vendedor)
from src.utils.excepciones import DatoInvalidoError

from src.controllers.auth_controller import AuthController
from src.models.usuario import Usuario
from src.repositories.usuario_repositorio import UsuarioRepositorio
from src.utils.excepciones import CredencialesInvalidasError
from tests.utilidades_prueba import PruebaConCSV


class TestUsuario(unittest.TestCase):

    def test_factory_crea_la_subclase_correcta(self):
        self.assertIsInstance(UsuarioFactory.crear("Administrador", "a", "1"), Administrador)
        self.assertIsInstance(UsuarioFactory.crear("Vendedor", "v", "1"), Vendedor)
        self.assertIsInstance(UsuarioFactory.crear("Cajero", "c", "1"), Cajero)

    def test_rol_desconocido_lanza_error(self):
        with self.assertRaises(DatoInvalidoError):
            UsuarioFactory.crear("Gerente", "g", "1")

    def test_permisos_por_rol(self):
        vendedor = Vendedor("v", "1")
        cajero = Cajero("c", "1")
        admin = Administrador("a", "1")
        self.assertTrue(vendedor.puede(Permiso.VENTA_CONTADO))
        self.assertFalse(vendedor.puede(Permiso.ELIMINAR_PRODUCTO))
        self.assertTrue(cajero.puede(Permiso.REGISTRAR_PAGO))
        self.assertFalse(cajero.puede(Permiso.VENTA_CONTADO))
        self.assertTrue(all(admin.puede(p) for p in Permiso.todos()))

    def test_validar_password(self):
        usuario = Vendedor("v", "secreta")
        self.assertTrue(usuario.validar_password("secreta"))
        self.assertFalse(usuario.validar_password("otra"))



class TestLogin(PruebaConCSV):

    def test_password_se_guarda_cifrada(self):
        usuario = Vendedor("v", "secreta")
        self.assertNotEqual(usuario.password_hash, "secreta")
        self.assertEqual(usuario.password_hash, Usuario.cifrar("secreta"))

    def test_usuarios_iniciales_y_login(self):
        auth = AuthController(UsuarioRepositorio())
        self.assertIsInstance(auth.iniciar_sesion("admin", "1234"), Administrador)
        # Al volver a leer el CSV el login sigue funcionando (se lee el hash).
        auth = AuthController(UsuarioRepositorio())
        self.assertIsInstance(auth.iniciar_sesion("cajero", "1234"), Cajero)

    def test_credenciales_incorrectas(self):
        auth = AuthController(UsuarioRepositorio())
        with self.assertRaises(CredencialesInvalidasError):
            auth.iniciar_sesion("admin", "mala")
        with self.assertRaises(CredencialesInvalidasError):
            auth.iniciar_sesion("noexiste", "1234")


if __name__ == "__main__":
    unittest.main()
