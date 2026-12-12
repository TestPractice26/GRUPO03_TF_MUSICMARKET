"""Prueba de punta a punta con archivos CSV temporales.

Responsable: Carlos Cruz.
"""

import tempfile
import unittest

from src.controllers.venta_controller import VentaController
from src.models.cliente import Cliente
from src.models.producto import Producto
from src.repositories.cliente_repositorio import ClienteRepositorio
from src.repositories.financiamiento_repositorio import FinanciamientoRepositorio
from src.repositories.gestor_csv import GestorCSV
from src.repositories.producto_repositorio import ProductoRepositorio
from src.repositories.venta_repositorio import VentaRepositorio
from src.utils.excepciones import RegistroDuplicadoError, StockInsuficienteError


class TestIntegracion(unittest.TestCase):

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self._carpeta_original = GestorCSV().carpeta
        GestorCSV().carpeta = self._tmp.name
        GestorCSV().preparar()

    def tearDown(self):
        GestorCSV().carpeta = self._carpeta_original
        self._tmp.cleanup()

    def _repos(self):
        productos = ProductoRepositorio()
        clientes = ClienteRepositorio()
        financiamientos = FinanciamientoRepositorio()
        ventas = VentaRepositorio(clientes, productos, financiamientos)
        return productos, clientes, financiamientos, ventas

    def test_singleton(self):
        self.assertIs(GestorCSV(), GestorCSV())

    def test_venta_financiada_se_guarda_y_se_recupera(self):
        productos, clientes, financiamientos, ventas = self._repos()
        productos.agregar(Producto("G01", "Guitarra", "Guitarras", "Yamaha", 500, 3, 1))
        clientes.agregar(Cliente("12345678", "Ana", "987654321", "ana@mail.com"))
        with self.assertRaises(RegistroDuplicadoError):
            clientes.agregar(Cliente("12345678", "Otra", "987654321", "o@mail.com"))

        ctrl = VentaController(ventas, productos, clientes, financiamientos)
        detalles = []
        ctrl.agregar_item(detalles, "G01", 2)
        with self.assertRaises(StockInsuficienteError):
            ctrl.agregar_item(detalles, "G01", 2)  # solo queda 1
        venta = ctrl.preparar_venta("Financiado", clientes.obtener("12345678"),
                                    detalles, inicial=100, numero_cuotas=6)
        ctrl.confirmar_venta(venta)

        # Se vuelve a leer todo desde los CSV, como al reiniciar el programa.
        productos, clientes, financiamientos, ventas = self._repos()
        self.assertEqual(productos.obtener("G01").stock, 1)
        recuperada = ventas.obtener(venta.id)
        self.assertEqual(recuperada.tipo, "Financiado")
        self.assertEqual(recuperada.total, 1000.00)
        self.assertEqual(len(recuperada.financiamiento.cuotas), 6)
        self.assertTrue(ventas.producto_tiene_ventas("G01"))


if __name__ == "__main__":
    unittest.main()
