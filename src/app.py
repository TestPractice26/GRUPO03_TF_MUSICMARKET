"""Arma el sistema: crea repositorios, controladores y vistas.

Responsable: Carlos Cruz.

Patrón MVC: models (datos y reglas), controllers (lógica de cada caso
de uso) y views (lo que ve el usuario). La app solo los conecta.
"""

from src.controllers.auth_controller import AuthController
from src.controllers.cliente_controller import ClienteController
from src.controllers.financiamiento_controller import FinanciamientoController
from src.controllers.producto_controller import ProductoController
from src.controllers.reporte_controller import ReporteController
from src.controllers.venta_controller import VentaController
from src.models.usuario import Permiso
from src.repositories.cliente_repositorio import ClienteRepositorio
from src.repositories.financiamiento_repositorio import FinanciamientoRepositorio
from src.repositories.gestor_csv import GestorCSV
from src.repositories.producto_repositorio import ProductoRepositorio
from src.repositories.usuario_repositorio import UsuarioRepositorio
from src.repositories.venta_repositorio import VentaRepositorio
from src.views.cliente_view import ClienteView
from src.views.financiamiento_view import FinanciamientoView
from src.views.login_view import LoginView
from src.views.menu_view import MenuView, OpcionMenu
from src.views.producto_view import ProductoView
from src.views.reporte_view import ReporteView
from src.views.venta_view import VentaView


class MusicMarketApp:

    def __init__(self):
        GestorCSV().preparar()

        # Repositorios (el orden importa: ventas necesita a los demás).
        usuarios = UsuarioRepositorio()
        productos = ProductoRepositorio()
        clientes = ClienteRepositorio()
        financiamientos = FinanciamientoRepositorio()
        ventas = VentaRepositorio(clientes, productos, financiamientos)

        # Vistas, cada una con su controlador.
        self.login = LoginView(AuthController(usuarios))
        producto = ProductoView(ProductoController(productos, ventas))
        cliente = ClienteView(ClienteController(clientes))
        venta = VentaView(VentaController(ventas, productos, clientes, financiamientos))
        pago = FinanciamientoView(FinanciamientoController(financiamientos))
        reporte = ReporteView(ReporteController(ventas, financiamientos, clientes))

        self.menu = MenuView([
            OpcionMenu("Registrar producto", Permiso.REGISTRAR_PRODUCTO, producto.registrar),
            OpcionMenu("Listar productos", Permiso.BUSCAR_PRODUCTO, producto.listar),
            OpcionMenu("Buscar productos", Permiso.BUSCAR_PRODUCTO, producto.buscar),
            OpcionMenu("Modificar producto", Permiso.MODIFICAR_PRODUCTO, producto.modificar),
            OpcionMenu("Eliminar producto", Permiso.ELIMINAR_PRODUCTO, producto.eliminar),
            OpcionMenu("Alerta de stock bajo", Permiso.ALERTA_STOCK, producto.alerta_stock),
            OpcionMenu("Registrar cliente", Permiso.REGISTRAR_CLIENTE, cliente.registrar),
            OpcionMenu("Listar clientes", Permiso.REGISTRAR_CLIENTE, cliente.listar),
            OpcionMenu("Actualizar cliente", Permiso.ACTUALIZAR_CLIENTE, cliente.actualizar),
            OpcionMenu("Venta al contado", Permiso.VENTA_CONTADO, venta.venta_contado),
            OpcionMenu("Venta financiada", Permiso.VENTA_FINANCIADA, venta.venta_financiada),
            OpcionMenu("Registrar pago de cuota", Permiso.REGISTRAR_PAGO, pago.registrar_pago),
            OpcionMenu("Consultar financiamientos", Permiso.CONSULTAR_FINANCIAMIENTO, pago.consultar),
            OpcionMenu("Historial de ventas", Permiso.HISTORIAL_VENTAS, reporte.historial),
            OpcionMenu("Reporte de ventas y deudas", Permiso.REPORTES, reporte.reporte),
        ])

    def ejecutar(self):
        # Al cerrar sesión se vuelve al login (P02 → P01), como en el informe.
        # El programa termina cuando en el login se deja el usuario vacío.
        while True:
            usuario = self.login.mostrar()
            if usuario is None:
                print("Hasta pronto.")
                return
            self.menu.mostrar(usuario)
