"""Configuración general del sistema.  Responsable: Carlos Cruz."""

import os

# Carpeta raíz del repositorio (la que contiene main.py).
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Carpeta donde se guardan los archivos CSV.
CARPETA_DATOS = os.path.join(RAIZ, "data")

# Columnas de cada archivo CSV.
ESQUEMAS = {
    "productos": ["codigo", "nombre", "categoria", "marca",
                  "precio", "stock", "stock_minimo"],
    "clientes": ["dni", "nombres", "telefono", "correo", "direccion"],
    "usuarios": ["usuario", "password_hash", "rol"],
    "ventas": ["id", "dni", "fecha", "tipo", "total"],
    "detalles": ["id_venta", "codigo", "cantidad", "precio", "subtotal"],
    "financiamientos": ["id", "id_venta", "dni", "monto",
                        "inicial", "tasa", "numero_cuotas"],
    "cuotas": ["id", "id_financiamiento", "numero", "vencimiento",
               "importe", "estado", "fecha_pago"],
}

# Reglas del negocio.
CATEGORIAS = ("Guitarras", "Teclados", "Percusión", "Vientos", "Accesorios")
PLAZOS_PERMITIDOS = (6, 12, 18, 24)
TASA_MENSUAL = 1.5  # % mensual de ejemplo

# Usuarios iniciales para poder ingresar y probar cada rol.
# Al guardarlos en el CSV la contraseña se cifra (ver Usuario.cifrar).
USUARIOS_INICIALES = [
    {"usuario": "admin", "password": "1234", "rol": "Administrador"},
    {"usuario": "vendedor", "password": "1234", "rol": "Vendedor"},
    {"usuario": "cajero", "password": "1234", "rol": "Cajero"},
]
