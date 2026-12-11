"""Punto de entrada del sistema Music Market.

Ejecutar desde la carpeta raíz del repositorio:
    python main.py
"""

from src.app import MusicMarketApp


if __name__ == "__main__":
    try:
        MusicMarketApp().ejecutar()
    except (KeyboardInterrupt, EOFError):
        # Ctrl+C o fin de la entrada: salir sin mostrar el error de Python.
        print("\nPrograma terminado.")
