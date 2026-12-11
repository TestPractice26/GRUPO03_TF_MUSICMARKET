"""Funciones auxiliares sin estado.  Responsable: Carlos Cruz."""

import uuid
from calendar import monthrange
from datetime import date


def generar_id():
    """Devuelve un identificador corto, p. ej. 'A1B2C3D4'."""
    return str(uuid.uuid4())[:8].upper()


def hoy():
    return date.today().isoformat()


def sumar_meses(fecha, meses):
    """Suma `meses` a una fecha y devuelve el resultado en formato ISO.
    Si el día no existe en el mes destino (31 → febrero) usa el último."""
    mes = fecha.month - 1 + meses
    anio = fecha.year + mes // 12
    mes = mes % 12 + 1
    dia = min(fecha.day, monthrange(anio, mes)[1])
    return date(anio, mes, dia).isoformat()
