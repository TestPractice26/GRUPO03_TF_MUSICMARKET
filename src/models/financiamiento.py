"""Financiamiento y cuotas (HU05 cálculo, HU06, HU07).

Responsable: Limberg Martinez.

Relación de composición (S5): un Financiamiento contiene sus Cuotas;
las cuotas no existen sin su financiamiento.
"""

from datetime import date

from src.config import PLAZOS_PERMITIDOS, TASA_MENSUAL
from src.utils.excepciones import (DatoInvalidoError,
                                   OperacionNoPermitidaError,
                                   RegistroNoEncontradoError)
from src.utils.helpers import generar_id, hoy, sumar_meses


class Cuota:

    PENDIENTE = "Pendiente"
    PAGADA = "Pagada"

    def __init__(self, numero, vencimiento, importe,
                 estado=PENDIENTE, fecha_pago="", id=None):
        self.id = id or generar_id()
        self.numero = int(numero)
        self.vencimiento = vencimiento
        self.importe = round(float(importe), 2)
        self.estado = estado
        self.fecha_pago = fecha_pago

    def esta_pagada(self):
        return self.estado == Cuota.PAGADA

    def pagar(self, monto):
        if self.esta_pagada():
            raise OperacionNoPermitidaError(
                f"La cuota {self.numero} ya fue pagada.")
        if round(monto, 2) != self.importe:
            raise DatoInvalidoError(
                f"El monto debe ser S/ {self.importe:.2f}.")
        self.estado = Cuota.PAGADA
        self.fecha_pago = hoy()

    def __str__(self):
        return (f"Cuota {self.numero} | vence {self.vencimiento} | "
                f"S/ {self.importe:.2f} | {self.estado}")


class Financiamiento:

    def __init__(self, id_venta, dni_cliente, monto_total, inicial,
                 numero_cuotas, tasa=TASA_MENSUAL, id=None, cuotas=None):
        monto_total = float(monto_total)
        inicial = float(inicial)
        numero_cuotas = int(numero_cuotas)

        if inicial < 0 or inicial >= monto_total:
            raise DatoInvalidoError(
                "La cuota inicial debe ser mayor o igual a 0 y menor al total.")
        if numero_cuotas not in PLAZOS_PERMITIDOS:
            raise DatoInvalidoError(
                f"El plazo debe ser {', '.join(map(str, PLAZOS_PERMITIDOS))} cuotas.")

        self.id = id or generar_id()
        self.id_venta = id_venta
        self.dni_cliente = dni_cliente
        self.monto_total = monto_total
        self.inicial = inicial
        self.numero_cuotas = numero_cuotas
        self.tasa = float(tasa)
        # Composición: si no vienen del CSV, se genera el cronograma.
        self.cuotas = cuotas if cuotas is not None else self.generar_cronograma()

    @property
    def monto_financiado(self):
        return round(self.monto_total - self.inicial, 2)

    def _cuota_exacta(self):
        """Cuota fija (sistema francés): C = M·i / (1 − (1 + i)^−n)."""
        i = self.tasa / 100
        n = self.numero_cuotas
        m = self.monto_financiado
        if i == 0:
            return m / n
        return (m * i) / (1 - (1 + i) ** (-n))

    def calcular_cuota(self):
        return round(self._cuota_exacta(), 2)

    def generar_cronograma(self, fecha_inicio=None):
        fecha_inicio = fecha_inicio or date.today()
        n = self.numero_cuotas
        importe = self.calcular_cuota()
        # La última cuota absorbe los céntimos del redondeo, para que la suma
        # de las cuotas sea exactamente el total a pagar (p. ej. 1000 / 6).
        ultima = round(self._cuota_exacta() * n - importe * (n - 1), 2)
        return [Cuota(k, sumar_meses(fecha_inicio, k), importe if k < n else ultima)
                for k in range(1, n + 1)]

    def cuotas_pagadas(self):
        return [c for c in self.cuotas if c.esta_pagada()]

    def cuotas_pendientes(self):
        return [c for c in self.cuotas if not c.esta_pagada()]

    def saldo_pendiente(self):
        return round(sum(c.importe for c in self.cuotas_pendientes()), 2)

    def buscar_cuota(self, numero):
        for cuota in self.cuotas:
            if cuota.numero == numero:
                return cuota
        raise RegistroNoEncontradoError(f"No existe la cuota {numero}.")

    def primera_pendiente(self):
        """La siguiente cuota que toca pagar (None si ya se pagó todo)."""
        pendientes = self.cuotas_pendientes()
        return min(pendientes, key=lambda c: c.numero) if pendientes else None

    def pagar_cuota(self, numero, monto):
        cuota = self.buscar_cuota(numero)
        siguiente = self.primera_pendiente()
        # Las cuotas se pagan en orden: no se puede saltar una pendiente.
        if not cuota.esta_pagada() and cuota is not siguiente:
            raise OperacionNoPermitidaError(
                f"Primero debe pagarse la cuota {siguiente.numero}.")
        cuota.pagar(monto)

    def __str__(self):
        return (f"Financiamiento {self.id} | Financiado: "
                f"S/ {self.monto_financiado:.2f} | {self.numero_cuotas} cuotas "
                f"| Saldo: S/ {self.saldo_pendiente():.2f}")
