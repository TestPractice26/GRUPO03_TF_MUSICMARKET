"""Cliente de la tienda (HU03, HU09).

Responsable: Clark Rios.
"""

from src.utils.excepciones import DatoInvalidoError


class Cliente:

    def __init__(self, dni, nombres, telefono, correo, direccion=""):
        if len(dni) != 8 or not dni.isdigit():
            raise DatoInvalidoError("El DNI debe tener 8 dígitos.")
        nombres = " ".join(nombres.split())
        if not nombres:
            raise DatoInvalidoError("Los nombres son obligatorios.")
        if not all(letra.isalpha() or letra == " " for letra in nombres):
            raise DatoInvalidoError("Los nombres solo pueden tener letras y espacios.")

        self.__dni = dni
        self.__nombres = nombres
        # Los setters validan; así registrar y actualizar usan la misma regla.
        self.telefono = telefono
        self.correo = correo
        self.direccion = direccion

    @property
    def dni(self):
        # Solo lectura: el DNI no cambia una vez registrado.
        return self.__dni

    @property
    def nombres(self):
        # Solo lectura: según el informe (P04) no se edita al actualizar.
        return self.__nombres

    @property
    def telefono(self):
        return self.__telefono

    @telefono.setter
    def telefono(self, valor):
        if len(valor) != 9 or not valor.isdigit():
            raise DatoInvalidoError("El teléfono debe tener 9 dígitos.")
        self.__telefono = valor

    @property
    def correo(self):
        return self.__correo

    @correo.setter
    def correo(self, valor):
        if "@" not in valor or "." not in valor.split("@")[-1]:
            raise DatoInvalidoError("Correo inválido.")
        self.__correo = valor

    @property
    def direccion(self):
        return self.__direccion

    @direccion.setter
    def direccion(self, valor):
        valor = (valor or "").strip()
        if len(valor) > 100:
            raise DatoInvalidoError("La dirección admite hasta 100 caracteres.")
        self.__direccion = valor

    def actualizar_contacto(self, telefono, correo, direccion):
        # Se valida todo antes de cambiar nada (no queda a medias).
        Cliente(self.dni, self.nombres, telefono, correo, direccion)
        self.telefono = telefono
        self.correo = correo
        self.direccion = direccion

    def __str__(self):
        return f"{self.dni} | {self.nombres} | {self.telefono} | {self.correo}"
