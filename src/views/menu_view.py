"""Pantalla P02 – Menú principal.  Responsable: Carlos Cruz.

Muestra solo las opciones que el rol del usuario puede usar
(polimorfismo: usuario.puede() cambia según la subclase).
"""

from src.utils.excepciones import MusicMarketError


class OpcionMenu:

    def __init__(self, texto, permiso, accion):
        self.texto = texto
        self.permiso = permiso
        self.accion = accion


class MenuView:

    def __init__(self, opciones):
        self._opciones = opciones

    def mostrar(self, usuario):
        disponibles = [o for o in self._opciones if usuario.puede(o.permiso)]

        while True:
            print(f"\n========== MUSIC MARKET | {usuario} ==========")
            for numero, opcion in enumerate(disponibles, start=1):
                print(f"{numero}. {opcion.texto}")
            print("0. Cerrar sesión")

            eleccion = input("Selecciona una opción: ").strip()
            if eleccion == "0":
                print("Sesión cerrada.")
                return
            if not eleccion.isdigit() or not 1 <= int(eleccion) <= len(disponibles):
                print("Opción no válida.")
                continue

            try:
                disponibles[int(eleccion) - 1].accion()
            except MusicMarketError as error:
                # Red de seguridad: cualquier error del negocio no cierra el programa.
                print(f"Error: {error}")
