"""Repositorio genérico.
Patrón Repository: separa la lógica del negocio de la forma de guardar.
Cada subclase solo indica cómo convertir una fila CSV ↔ objeto
(herencia + polimorfismo con métodos abstractos).
"""

from abc import ABC, abstractmethod

from src.repositories.gestor_csv import GestorCSV
from src.utils.excepciones import (RegistroDuplicadoError,
                                   RegistroNoEncontradoError)


class Repositorio(ABC):

    archivo = None  # nombre del CSV, lo define cada subclase

    def __init__(self):
        self._gestor = GestorCSV()
        self._elementos = self._cargar()

    # ---- Lo que cada subclase debe implementar ----

    @abstractmethod
    def _a_objeto(self, fila):
        """Convierte un diccionario del CSV en un objeto."""

    @abstractmethod
    def _a_fila(self, objeto):
        """Convierte un objeto en un diccionario para el CSV."""

    @abstractmethod
    def clave(self, objeto):
        """Valor que identifica al objeto (código, DNI, id...)."""

    # ---- Comportamiento común ----

    def _cargar(self):
        return [self._a_objeto(fila) for fila in self._gestor.leer(self.archivo)]

    def guardar(self):
        self._gestor.guardar(self.archivo,
                             [self._a_fila(o) for o in self._elementos])

    def listar(self):
        return list(self._elementos)

    def buscar(self, valor):
        for objeto in self._elementos:
            if self.clave(objeto) == valor:
                return objeto
        return None

    def obtener(self, valor):
        """Como buscar, pero lanza excepción si no existe."""
        objeto = self.buscar(valor)
        if objeto is None:
            raise RegistroNoEncontradoError(f"No se encontró '{valor}'.")
        return objeto

    def agregar(self, objeto):
        if self.buscar(self.clave(objeto)) is not None:
            raise RegistroDuplicadoError(
                f"Ya existe un registro con '{self.clave(objeto)}'.")
        self._elementos.append(objeto)
        self.guardar()

    def eliminar(self, valor):
        self._elementos.remove(self.obtener(valor))
        self.guardar()
