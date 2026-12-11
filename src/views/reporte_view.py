"""Historial de ventas (HU10) y reportes (HU13).  Responsable: Clark Rios."""

from src.utils.entradas import pedir_texto
from src.utils.excepciones import MusicMarketError


class ReporteView:

    def __init__(self, reporte_controller):
        self._ctrl = reporte_controller

    def historial(self):
        print("\n--- Historial de ventas ---")
        dni = pedir_texto("DNI del cliente (Enter para todos): ", obligatorio=False)
        desde = pedir_texto("Desde AAAA-MM-DD (Enter sin límite): ", obligatorio=False)
        hasta = pedir_texto("Hasta AAAA-MM-DD (Enter sin límite): ", obligatorio=False)
        try:
            ventas = self._ctrl.historial(dni, desde, hasta)
        except MusicMarketError as error:
            print(f"Error: {error}")
            return
        for v in ventas:
            productos = ", ".join(f"{d.producto.nombre} x{d.cantidad}" for d in v.detalles)
            print(f"{v.fecha} | {v.cliente.nombres} | {v.tipo} | "
                  f"S/ {v.total:.2f} | {productos}")
        if not ventas:
            print("No hay ventas registradas.")

    def reporte(self):
        print("\n--- Reporte de ventas y deudas ---")
        desde = pedir_texto("Desde AAAA-MM-DD (Enter sin límite): ", obligatorio=False)
        hasta = pedir_texto("Hasta AAAA-MM-DD (Enter sin límite): ", obligatorio=False)
        try:
            total = self._ctrl.total_vendido(desde, hasta)
        except MusicMarketError as error:
            print(f"Error: {error}")
            return
        print(f"Total vendido: S/ {total:.2f}")
        print(f"Deuda pendiente total: S/ {self._ctrl.deuda_pendiente():.2f}")
        deudores = self._ctrl.clientes_con_deuda()
        if deudores:
            print("Clientes con cuotas pendientes:")
            for cliente, saldo in deudores:
                nombre = cliente.nombres if cliente else "Desconocido"
                print(f"  {nombre} | S/ {saldo:.2f}")
