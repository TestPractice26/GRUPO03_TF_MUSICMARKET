"""Responsable: Limberg Martinez.

Guarda dos archivos: financiamientos.csv y cuotas.csv.
"""

from src.models.financiamiento import Cuota, Financiamiento
from src.repositories.repositorio import Repositorio


class FinanciamientoRepositorio(Repositorio):

    archivo = "financiamientos"

    def _cargar(self):
        # Primero agrupamos las cuotas por financiamiento.
        self._cuotas_por_fin = {}
        for fila in self._gestor.leer("cuotas"):
            cuota = Cuota(fila["numero"], fila["vencimiento"], fila["importe"],
                          fila["estado"], fila["fecha_pago"], fila["id"])
            self._cuotas_por_fin.setdefault(fila["id_financiamiento"], []).append(cuota)
        return super()._cargar()

    def _a_objeto(self, fila):
        cuotas = sorted(self._cuotas_por_fin.get(fila["id"], []),
                        key=lambda c: c.numero)
        return Financiamiento(fila["id_venta"], fila["dni"], fila["monto"],
                              fila["inicial"], fila["numero_cuotas"],
                              fila["tasa"], id=fila["id"], cuotas=cuotas)

    def _a_fila(self, f):
        return {"id": f.id, "id_venta": f.id_venta, "dni": f.dni_cliente,
                "monto": f"{f.monto_total:.2f}", "inicial": f"{f.inicial:.2f}",
                "tasa": f.tasa, "numero_cuotas": f.numero_cuotas}

    def clave(self, financiamiento):
        return financiamiento.id

    def guardar(self):
        super().guardar()
        filas = []
        for f in self._elementos:
            for c in f.cuotas:
                filas.append({"id": c.id, "id_financiamiento": f.id,
                              "numero": c.numero, "vencimiento": c.vencimiento,
                              "importe": f"{c.importe:.2f}", "estado": c.estado,
                              "fecha_pago": c.fecha_pago})
        self._gestor.guardar("cuotas", filas)

    def de_cliente(self, dni):
        return [f for f in self._elementos if f.dni_cliente == dni]

    def de_venta(self, id_venta):
        for f in self._elementos:
            if f.id_venta == id_venta:
                return f
        return None
