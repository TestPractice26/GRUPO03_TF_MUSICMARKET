"""Pruebas de Cliente.  Responsable: Clark Rios."""

import unittest

from src.models.cliente import Cliente
from src.utils.excepciones import DatoInvalidoError

from src.controllers.cliente_controller import ClienteController
from src.controllers.reporte_controller import ReporteController
from src.models.financiamiento import Financiamiento
from src.models.producto import Producto
from src.models.venta import DetalleVenta, VentaContado
from src.utils.excepciones import RegistroDuplicadoError
from tests.utilidades_prueba import PruebaConCSV


class TestCliente(unittest.TestCase):

    def test_cliente_valido(self):
        c = Cliente("12345678", "Ana Pérez", "987654321", "ana@mail.com")
        self.assertEqual(c.dni, "12345678")

    def test_dni_invalido(self):
        with self.assertRaises(DatoInvalidoError):
            Cliente("1234", "Ana", "987654321", "ana@mail.com")

    def test_telefono_invalido(self):
        with self.assertRaises(DatoInvalidoError):
            Cliente("12345678", "Ana", "98765", "ana@mail.com")

    def test_correo_invalido(self):
        with self.assertRaises(DatoInvalidoError):
            Cliente("12345678", "Ana", "987654321", "ana.mail.com")

    def test_actualizar_contacto_valida_los_datos(self):
        c = Cliente("12345678", "Ana", "987654321", "ana@mail.com")
        with self.assertRaises(DatoInvalidoError):
            c.actualizar_contacto("123", "ana@mail.com", "Lima")
        c.actualizar_contacto("912345678", "ana@nuevo.pe", "Lima")
        self.assertEqual(c.telefono, "912345678")



class TestClienteValidaciones(unittest.TestCase):

    def test_reglas_de_validacion_por_campo(self):
        # Las mismas reglas que usan las pantallas para volver a pedir un dato.
        Cliente.validar_telefono("987654321")
        with self.assertRaises(DatoInvalidoError):
            Cliente.validar_telefono("98765")
        with self.assertRaises(DatoInvalidoError):
            Cliente.validar_correo("ana@mail")
        with self.assertRaises(DatoInvalidoError):
            Cliente.validar_dni("1234567a")

    def test_nombres_solo_letras(self):
        Cliente("12345678", "José Peña", "987654321", "j@mail.com")
        with self.assertRaises(DatoInvalidoError):
            Cliente("12345678", "Ana 2", "987654321", "a@mail.com")

    def test_direccion_maximo_100(self):
        with self.assertRaises(DatoInvalidoError):
            Cliente("12345678", "Ana", "987654321", "a@mail.com", "x" * 101)


class TestClientesYReportes(PruebaConCSV):

    def setUp(self):
        super().setUp()
        productos, self.clientes, self.fin, self.ventas = self.crear_repositorios()
        self.ctrl = ClienteController(self.clientes)
        self.reportes = ReporteController(self.ventas, self.fin, self.clientes)
        self.ana = self.ctrl.registrar("12345678", "Ana", "987654321", "ana@mail.com", "")
        self.luis = self.ctrl.registrar("87654321", "Luis", "912345678", "luis@mail.com", "")
        guitarra = Producto("G01", "Guitarra", "Guitarras", "Yamaha", 500, 10, 1)
        self.ventas.agregar(VentaContado(self.ana, [DetalleVenta(guitarra, 1)],
                                         fecha="2026-01-10"))
        self.ventas.agregar(VentaContado(self.luis, [DetalleVenta(guitarra, 2)],
                                         fecha="2026-03-05"))

    def test_dni_duplicado_y_listado(self):
        with self.assertRaises(RegistroDuplicadoError):
            self.ctrl.registrar("12345678", "Otra", "987654321", "o@mail.com", "")
        self.assertEqual([c.nombres for c in self.ctrl.listar()], ["Ana", "Luis"])

    def test_dni_se_valida_al_inicio(self):
        with self.assertRaises(RegistroDuplicadoError):
            self.ctrl.verificar_dni_disponible("12345678")
        with self.assertRaises(DatoInvalidoError):
            self.ctrl.verificar_dni_disponible("123")
        self.ctrl.verificar_dni_disponible("11112222")  # libre: no lanza error

    def test_historial_por_cliente_y_fechas(self):
        self.assertEqual(len(self.reportes.historial()), 2)
        self.assertEqual(len(self.reportes.historial(dni="12345678")), 1)
        self.assertEqual(len(self.reportes.historial(desde="2026-02-01")), 1)
        self.assertEqual(self.reportes.total_vendido("2026-01-01", "2026-01-31"), 500)

    def test_fechas_invalidas(self):
        with self.assertRaises(DatoInvalidoError):
            self.reportes.historial(desde="2026-1-5")
        with self.assertRaises(DatoInvalidoError):
            self.reportes.historial(desde="2026-05-01", hasta="2026-01-01")

    def test_clientes_con_deuda(self):
        f = Financiamiento("V1", "12345678", 1100, 100, 6, 0)
        self.fin.agregar(f)
        self.assertEqual(self.reportes.deuda_pendiente(), 1000)
        f.pagar_cuota(1, f.cuotas[0].importe)
        deudores = self.reportes.clientes_con_deuda()
        self.assertEqual(deudores[0][0].nombres, "Ana")
        self.assertAlmostEqual(deudores[0][1], 833.33, places=2)


if __name__ == "__main__":
    unittest.main()
