"""Base para pruebas que usan repositorios.  Responsable: Carlos Cruz.

Cada prueba trabaja con CSV en una carpeta temporal, así nunca se
tocan los datos reales de data/.
"""

import tempfile
import unittest

from src.repositories.cliente_repositorio import ClienteRepositorio
from src.repositories.financiamiento_repositorio import FinanciamientoRepositorio
from src.repositories.gestor_csv import GestorCSV
from src.repositories.producto_repositorio import ProductoRepositorio
from src.repositories.venta_repositorio import VentaRepositorio


class PruebaConCSV(unittest.TestCase):

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self._carpeta_original = GestorCSV().carpeta
        GestorCSV().carpeta = self._tmp.name
        GestorCSV().preparar()

    def tearDown(self):
        GestorCSV().carpeta = self._carpeta_original
        self._tmp.cleanup()

    def crear_repositorios(self):
        """Devuelve (productos, clientes, financiamientos, ventas) leídos del CSV."""
        productos = ProductoRepositorio()
        clientes = ClienteRepositorio()
        financiamientos = FinanciamientoRepositorio()
        ventas = VentaRepositorio(clientes, productos, financiamientos)
        return productos, clientes, financiamientos, ventas
