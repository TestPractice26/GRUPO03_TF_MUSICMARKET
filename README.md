# Music Market – Sistema de gestión comercial

Trabajo final de **IS275 Fundamentos de Programación 2** (UPC, Grupo 03).
Sistema en Python orientado a objetos para gestionar productos, clientes,
ventas al contado y financiadas, y el pago de cuotas de una tienda de
instrumentos musicales.

## Cómo ejecutar

Requiere Python 3.10 o superior. No usa librerías externas.

```bash
python main.py
```

Usuarios de prueba (se crean solos la primera vez):

| Usuario  | Contraseña | Rol           |
|----------|------------|---------------|
| admin    | 1234       | Administrador |
| vendedor | 1234       | Vendedor      |
| cajero   | 1234       | Cajero        |

Las contraseñas no se muestran al escribirlas y en `data/usuarios.csv` solo
se guarda su hash SHA-256. Para salir del programa, deja el usuario vacío y
presiona Enter en el inicio de sesión.

Los datos se guardan en archivos CSV dentro de `data/` (no se suben a GitHub).
Si ejecutaste una versión anterior, borra los CSV de `data/` antes de probar.

## Cómo correr las pruebas

```bash
python -m unittest discover -s tests -t . -v
```

## Estructura

```
music-market/
├── main.py                 # punto de entrada
├── src/
│   ├── app.py              # conecta repositorios, controladores y vistas
│   ├── config.py           # rutas, columnas de los CSV y reglas del negocio
│   ├── models/             # clases del dominio (diagrama E.2)
│   ├── controllers/        # lógica de cada historia de usuario
│   ├── views/              # menú y pantallas de consola
│   ├── repositories/       # lectura/escritura de CSV (Repository + Singleton)
│   └── utils/              # excepciones, entradas por teclado, ayudas
├── tests/                  # pruebas unitarias (unittest)
├── data/                   # CSV generados al ejecutar
└── docs/
    ├── diagramas/          # music_market_clases.drawio (E.2 y E.3)
    ├── informe/            # informe Word del grupo
    └── evidencias/         # capturas para el anexo J
```

## Conceptos del curso aplicados

| Concepto | Dónde |
|---|---|
| Clases, objetos, encapsulamiento | `Producto`, `Cliente` y `Usuario` (atributos privados + `@property`) |
| Listas y diccionarios | `Venta.detalles`, `Financiamiento.cuotas`, CSV como `dict` |
| Herencia y polimorfismo | `Usuario` → `Administrador/Vendedor/Cajero`; `Venta` → `VentaContado/VentaFinanciada`; `Repositorio` → 5 repositorios |
| Clases abstractas | `Usuario`, `Venta`, `Repositorio` (`ABC` + `@abstractmethod`) |
| Relaciones entre clases | Asociación `Venta → Cliente`, composición `Venta ◆ DetalleVenta`, `VentaFinanciada ◆ Financiamiento ◆ Cuota` |
| Excepciones | `src/utils/excepciones.py` (jerarquía propia) y `try/except` en las vistas |
| Patrones de diseño | MVC, Repository, Singleton (`GestorCSV`), Factory (`VentaFactory`, `UsuarioFactory`) |

## Integrantes y módulos

| Integrante | Módulo |
|---|---|
| Carlos Cruz | Base, integración, menú, persistencia (`app.py`, `config.py`, `utils/`, `GestorCSV`, `Repositorio`) |
| Esteban Tenazoa | Usuarios y login (HU11) |
| Andrews Postillos | Productos y alerta de stock (HU01, HU02, HU08, HU12) |
| Clark Rios | Clientes, excepciones, historial y reportes (HU03, HU09, HU10, HU13) |
| Alex Gomez | Ventas al contado y financiadas (HU04, HU05) |
| Limberg Martinez | Financiamiento, cuotas y pagos (HU05, HU06, HU07) |
