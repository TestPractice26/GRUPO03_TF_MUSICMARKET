"""Acceso a los archivos CSV.
Patrón Singleton: toda la aplicación comparte una sola instancia
de GestorCSV, así no hay dos objetos escribiendo el mismo archivo.
"""

import csv
import os

from src.config import CARPETA_DATOS, ESQUEMAS


class GestorCSV:

    _instancia = None

    def __new__(cls):
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
            cls._instancia.carpeta = CARPETA_DATOS
        return cls._instancia

    def _ruta(self, nombre):
        return os.path.join(self.carpeta, nombre + ".csv")

    def preparar(self):
        """Crea la carpeta y los CSV vacíos si todavía no existen."""
        os.makedirs(self.carpeta, exist_ok=True)
        for nombre in ESQUEMAS:
            if not os.path.exists(self._ruta(nombre)):
                self.guardar(nombre, [])

    def leer(self, nombre):
        try:
            with open(self._ruta(nombre), "r", newline="", encoding="utf-8") as f:
                return list(csv.DictReader(f))
        except FileNotFoundError:
            return []

    def guardar(self, nombre, filas):
        os.makedirs(self.carpeta, exist_ok=True)
        with open(self._ruta(nombre), "w", newline="", encoding="utf-8") as f:
            escritor = csv.DictWriter(f, fieldnames=ESQUEMAS[nombre])
            escritor.writeheader()
            escritor.writerows(filas)
