"""Historial y reportes (HU10, HU13).  Responsable: Clark Rios."""

from datetime import date

from src.utils.excepciones import DatoInvalidoError


class ReporteController:

    def __init__(self, venta_repo, financiamiento_repo, cliente_repo):
        self._ventas = venta_repo
        self._financiamientos = financiamiento_repo
        self._clientes = cliente_repo

    @staticmethod
    def _validar_rango(desde, hasta):
        """Las fechas deben tener formato AAAA-MM-DD; vacío = sin límite."""
        for fecha in (desde, hasta):
            if fecha:
                try:
                    date.fromisoformat(fecha)
                except ValueError:
                    raise DatoInvalidoError(
                        f"Fecha no válida: '{fecha}'. Usa el formato AAAA-MM-DD.")
        if desde and hasta and desde > hasta:
            raise DatoInvalidoError("La fecha 'desde' no puede ser mayor que 'hasta'.")

    def historial(self, dni="", desde="", hasta=""):
        """Ventas filtradas por cliente y/o rango de fechas (AAAA-MM-DD)."""
        self._validar_rango(desde, hasta)
        ventas = [v for v in self._ventas.listar()
                  if (not dni or v.cliente.dni == dni)
                  and (not desde or v.fecha >= desde)
                  and (not hasta or v.fecha <= hasta)]
        return sorted(ventas, key=lambda v: v.fecha)

    def total_vendido(self, desde="", hasta=""):
        return round(sum(v.total for v in self.historial("", desde, hasta)), 2)

    def deuda_pendiente(self):
        return round(sum(f.saldo_pendiente()
                         for f in self._financiamientos.listar()), 2)

    def clientes_con_deuda(self):
        """Lista de (cliente, saldo) con cuotas pendientes."""
        saldos = {}
        for f in self._financiamientos.listar():
            if f.saldo_pendiente() > 0:
                saldos[f.dni_cliente] = saldos.get(f.dni_cliente, 0) + f.saldo_pendiente()
        return [(self._clientes.buscar(dni), round(saldo, 2))
                for dni, saldo in saldos.items()]
