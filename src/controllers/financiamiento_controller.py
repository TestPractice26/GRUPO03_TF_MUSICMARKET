"""Financiamientos y pagos (HU06, HU07).  Responsable: Limberg Martinez."""

from src.utils.excepciones import (OperacionNoPermitidaError,
                                   RegistroNoEncontradoError)


class FinanciamientoController:

    def __init__(self, financiamiento_repo):
        self._financiamientos = financiamiento_repo

    def de_cliente(self, dni):
        financiamientos = self._financiamientos.de_cliente(dni)
        if not financiamientos:
            raise RegistroNoEncontradoError(
                "El cliente no tiene financiamientos registrados.")
        return financiamientos

    def pendientes_de_cliente(self, dni):
        """Financiamientos del cliente que aún tienen cuotas por pagar."""
        pendientes = [f for f in self.de_cliente(dni) if f.cuotas_pendientes()]
        if not pendientes:
            raise RegistroNoEncontradoError(
                "El cliente no tiene cuotas pendientes.")
        return pendientes

    def obtener(self, id_financiamiento):
        return self._financiamientos.obtener(id_financiamiento.strip().upper())

    def obtener_de_cliente(self, dni, id_financiamiento):
        """Como obtener, pero verifica que el financiamiento sea de ese cliente."""
        financiamiento = self.obtener(id_financiamiento)
        if financiamiento.dni_cliente != dni:
            raise OperacionNoPermitidaError(
                "Ese financiamiento no pertenece al cliente indicado.")
        return financiamiento

    def registrar_pago(self, dni, id_financiamiento, numero_cuota, monto):
        financiamiento = self.obtener_de_cliente(dni, id_financiamiento)
        financiamiento.pagar_cuota(numero_cuota, monto)
        self._financiamientos.guardar()
        return financiamiento
