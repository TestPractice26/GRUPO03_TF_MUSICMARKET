"""Pantalla P07 – Pago de cuotas (HU06) y consulta de financiamiento (HU07).

Responsable: Limberg Martinez.
"""

from src.utils.entradas import pedir_decimal, pedir_texto
from src.utils.excepciones import MusicMarketError


class FinanciamientoView:

    def __init__(self, financiamiento_controller):
        self._ctrl = financiamiento_controller

    def consultar(self):
        print("\n--- Consultar financiamientos ---")
        try:
            for f in self._ctrl.de_cliente(pedir_texto("DNI del cliente: ")):
                print(f"\n{f}")
                print(f"Cuotas pagadas: {len(f.cuotas_pagadas())}")
                print(f"Cuotas pendientes: {len(f.cuotas_pendientes())}")
        except MusicMarketError as error:
            print(f"Error: {error}")

    def registrar_pago(self):
        print("\n--- Registrar pago de cuota ---")
        try:
            dni = pedir_texto("DNI del cliente: ")
            for f in self._ctrl.pendientes_de_cliente(dni):
                print(f)
            financiamiento = self._ctrl.obtener_de_cliente(
                dni, pedir_texto("Código del financiamiento: "))
            for cuota in financiamiento.cuotas:
                print(cuota)
            # Las cuotas se pagan en orden: se cobra la primera pendiente.
            siguiente = financiamiento.primera_pendiente()
            if siguiente is None:
                print("No hay cuotas pendientes.")
                return
            print(f"Cuota a pagar: {siguiente.numero} (S/ {siguiente.importe:.2f})")
            financiamiento = self._ctrl.registrar_pago(
                dni, financiamiento.id, siguiente.numero,
                pedir_decimal("Monto del pago: ", 0.01))
            print("Pago registrado. "
                  f"Saldo pendiente: S/ {financiamiento.saldo_pendiente():.2f}")
        except MusicMarketError as error:
            print(f"Error: {error}")
