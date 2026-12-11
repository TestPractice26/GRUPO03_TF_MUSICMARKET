# Organización del código, el repositorio y el planner

## 1. Qué archivo sube cada integrante

Cada persona es dueña de una **historia de usuario completa** (modelo +
repositorio + controlador + vista + pruebas). Así cada uno tiene commits
propios en varias carpetas y puede sustentar "su parte" de punta a punta,
como pide el enunciado en la exposición.

| Integrante | Archivos | HU | Tarea del planner |
|---|---|---|---|
| **Carlos Cruz** (líder / integración) | `main.py`, `src/app.py`, `src/config.py`, `src/utils/entradas.py`, `src/utils/helpers.py`, `src/repositories/gestor_csv.py`, `src/repositories/repositorio.py`, `src/views/menu_view.py`, `tests/test_integracion.py`, `tests/utilidades_prueba.py`, `README.md`, `.gitignore` | Menú (P02) | Crear repositorio GitHub; Configuración VS Code; Programar menú principal |
| **Esteban Tenazoa** | `src/models/usuario.py`, `src/repositories/usuario_repositorio.py`, `src/controllers/auth_controller.py`, `src/views/login_view.py`, `tests/test_usuario.py` | HU11 (P01) | Programar login y roles |
| **Andrews Postillos** | `src/models/producto.py`, `src/repositories/producto_repositorio.py`, `src/controllers/producto_controller.py`, `src/views/producto_view.py`, `tests/test_producto.py` | HU01, HU02, HU08, HU12 (P03) | Programar módulo de productos |
| **Clark Rios** | `src/utils/excepciones.py`, `src/models/cliente.py`, `src/repositories/cliente_repositorio.py`, `src/controllers/cliente_controller.py`, `src/controllers/reporte_controller.py`, `src/views/cliente_view.py`, `src/views/reporte_view.py`, `tests/test_cliente.py` | HU03, HU09, HU10, HU13 (P04) | Implementar control de excepciones; Programar clientes y reportes |
| **Alex Gomez** | `src/models/venta.py`, `src/repositories/venta_repositorio.py`, `src/controllers/venta_controller.py`, `src/views/venta_view.py`, `tests/test_venta.py` | HU04, HU05 (P05, P06) | Programar ventas |
| **Limberg Martinez** | `src/models/financiamiento.py`, `src/repositories/financiamiento_repositorio.py`, `src/controllers/financiamiento_controller.py`, `src/views/financiamiento_view.py`, `tests/test_financiamiento.py` | HU05 (cálculo), HU06, HU07 (P07) | Programar financiamiento y pagos |

### Orden de subida (por dependencias)

1. **Carlos**: esqueleto (carpetas, `__init__.py` vacíos, `config.py`, `utils/entradas.py`, `utils/helpers.py`, `.gitignore`, `README.md`).
2. **Clark**: `utils/excepciones.py` (todos lo importan).
3. **Carlos**: `gestor_csv.py`, `repositorio.py` y `tests/utilidades_prueba.py` (las pruebas de los demás la usan).
4. En paralelo, cada uno su modelo + prueba: Esteban, Andrews, Clark, Limberg. Alex después de Limberg (`venta.py` importa `Financiamiento`).
5. Cada uno su repositorio, controlador y vista.
6. **Carlos**: `menu_view.py`, `app.py`, `main.py` y `test_integracion.py`; prueba final con todos.

### Flujo de Git sugerido

- Cada integrante trabaja en una rama `feature/<modulo>` (ej. `feature/productos`) y abre un Pull Request a `main`; Carlos revisa y fusiona.
- Commits pequeños y con prefijo: `feat(productos): registrar producto`, `test(ventas): pruebas de VentaFactory`, `fix(clientes): validar correo`.
- Cada uno sube **sus propios** archivos desde su cuenta (es la evidencia del anexo J: "URL de GIT con sus commits por rol").
- Verificar `git config user.name` y `user.email` antes del primer commit, para que GitHub atribuya los commits a la cuenta correcta.

## 2. Tareas del planner a corregir

1. **Ninguna tarea pendiente tiene responsable ni fecha de vencimiento.** Todas las tareas "No iniciado" solo muestran a Carlos como creador. Asignar según la tabla de arriba y poner fechas antes de la semana 9.
2. **"Programar la lógica del negocio en Python" está en el depósito "Modelado UML (E2 y E3)"**: debe ir en "Desarrollo de Código". Además es demasiado grande para una persona: reemplazarla por una tarea por módulo (login, productos, clientes y reportes, ventas, financiamiento y pagos, menú e integración).
3. **"Programar las pantallas" y "(2)" no cubren todas las HU**: faltan menú principal (P02), búsqueda/modificación/eliminación de productos (HU02, HU08), actualizar cliente (HU09), consultas (HU07, HU10), alerta de stock (HU12) y reportes (HU13). Con la nueva división, cada tarea por módulo incluye su pantalla.
4. **Falta una tarea de pruebas unitarias.** El enunciado exige "aplicar pruebas a los métodos de negocio". Añadir "Pruebas unitarias del módulo" (una por integrante, en `tests/`).
5. **Falta una tarea de patrones de diseño.** El enunciado exige que el sistema use patrones y E.3 pide su diagrama. Ya existe "Diagrama de clases de patrones", pero falta su implementación (queda en el código: MVC, Repository, Singleton, Factory) y su explicación en el informe.
6. **El depósito "PRUEBAS (E4)" mezcla dos cosas**: E.4 del enunciado es el link del video, no las pruebas. Renombrarlo a "Video (E4) y pruebas" o separar.
7. **Faltan secciones del informe**: G. Recomendaciones y J. Anexos (evidencias de trabajo en equipo + URL de GitHub con commits por rol). "Bibliografía" (I) está solo como ítem de la lista de "Actualizar datos del informe"; conviene que sea tarea propia.
8. **"Configurar las actividades"** es ambigua; darle descripción o eliminarla.
9. **Duplicado**: "Carátula, Indice, introducción, Compilacion final" y "Compilación (unión) en un archivo único" repiten la compilación.
10. **Erratas**: "introdducción", "GitHUb", y a "Diseño de Pantallas (Primera Mitad: Módulo Base" y "(Segunda Mitad: Módulo Transaccional" les falta el ")".
11. **Corregir la sección 2.1 del informe (Diseño de pantallas)**: dice que el sistema usa Tkinter, pero el grupo decidió quedarse con menú de consola. Hay que cambiar ese texto y reemplazar las maquetas P01–P07 por capturas de la consola (añadir como tarea en "Subsanar observaciones").
12. **"Definir clases, atributos y métodos" y "Diseñar el diagrama UML"** dependen de esta estructura: tomar como base `docs/diagramas/music_market_clases.drawio`.

## 3. Estructura del repositorio

**¿Hacen falta carpetas?** Python funcionaría con un solo archivo, pero para
seis personas no conviene: todos editarían el mismo archivo (conflictos de
merge) y los commits no mostrarían quién hizo qué. Con un archivo por clase
o módulo cada persona tiene su parte visible. Tampoco hace falta más
profundidad: una carpeta por capa es suficiente.

| Carpeta | Decisión | Motivo |
|---|---|---|
| `src/models` | Mantener | Clases del dominio (E.2) |
| `src/controllers` | Mantener | Lógica de cada HU (la "C" de MVC) |
| `src/utils` | Mantener | Excepciones, entradas, ayudas |
| `src/views` | **Añadir** | Menú y pantallas (la "V" de MVC); separa `input/print` de la lógica |
| `src/repositories` | **Añadir** | Patrón Repository; aísla el CSV |
| `tests` | **Añadir** (en la raíz) | Pruebas exigidas por el enunciado |
| `data` | **Añadir** con `.gitkeep` | CSV generados; el `.gitignore` evita subirlos |
| `docs/diagramas`, `docs/informe`, `docs/evidencias` | Reorganizar `docs` | Diagrama draw.io, informe Word y capturas del anexo J |
| `assets` | **Eliminar** salvo que tengan imágenes | El programa es de consola y no usa imágenes; las capturas van en `docs/evidencias` |
| Otras (`services`, `config`, `database`, etc.) | Eliminar si están vacías | Git no guarda carpetas vacías y confunden al revisar |

En la entrega comprimida `GRUPO_03_TF_FP2_Ciclo.zip` basta con incluir el repo completo (el informe está en `docs/informe/`).

## 4. Diagrama de clases (draw.io)

`docs/diagramas/music_market_clases.drawio` tiene dos páginas:

- **E.2 Diagrama de clases del modelo**: clases de `src/models` y `src/utils/excepciones.py` con herencia, composición y asociación (con multiplicidades).
- **E.3 Patrones de diseño**: capas MVC (views, controllers), Repository con sus 5 subclases, Singleton `GestorCSV`; las Factory aparecen en E.2.

Cada clase está coloreada según su responsable (leyenda en el diagrama). Si alguien cambia un método en el código, debe actualizar su clase en el diagrama.

## 5. Cambios respecto a `music_market.py` original

- Los datos se manejan como **objetos** relacionados (antes eran diccionarios): esto evidencia "relaciones entre clases".
- Se añadieron jerarquías `Usuario` (roles con polimorfismo, reemplaza los `if rol == ...`) y `Repositorio`, más excepciones propias.
- Permisos alineados con el informe: consultar financiamientos (HU07) e historial (HU10) ahora son solo del Administrador (antes estaban abiertos a todos).
- HU10 ahora filtra por rango de fechas y HU13 lista los clientes con cuotas pendientes (el original no lo hacía).
- Modificar precio/stock y actualizar cliente reutilizan las validaciones de la clase (antes se saltaban la validación).
- El historial muestra los productos de cada venta, como pide el criterio de HU10.

## 6. Correcciones tras la revisión del código

| Integrante | Cambio |
|---|---|
| Carlos | "Cerrar sesión" vuelve al login y el programa termina dejando el usuario vacío; Ctrl+C sale sin mostrar error; base `PruebaConCSV` para probar con CSV temporales. |
| Esteban | Contraseña oculta con `getpass` y guardada como hash SHA-256 (`Usuario.cifrar`); pruebas del login con `AuthController`. |
| Andrews | Opción "Listar productos"; categoría elegida por número; "Modificar" permite corregir nombre, categoría, marca y stock mínimo (HU08); código en mayúsculas; pruebas del controlador (no eliminar con ventas). |
| Clark | Opción "Listar clientes"; nombres solo con letras y espacios, dirección hasta 100 caracteres; fechas del historial validadas (AAAA-MM-DD); pruebas de historial y reportes. |
| Alex | La venta financiada muestra el cronograma de pagos (HU05); cuota inicial y plazo se validan al momento; no se descuenta stock a medias; pruebas del controlador. |
| Limberg | Las cuotas se pagan en orden (se cobra la primera pendiente); se verifica que el financiamiento sea del DNI ingresado; la última cuota ajusta los céntimos del redondeo; pruebas de pagos. |

El diagrama `docs/diagramas/music_market_clases.drawio` ya incluye estos métodos.
Total: 52 pruebas (`python -m unittest discover -s tests -t . -v`).

**Pendiente en el informe (Word):** la sección 2.1 todavía dice Tkinter, y la
tabla del menú (P02) menciona un módulo "Configuración" que no existe: la
tasa mensual se define en `src/config.py` (`TASA_MENSUAL`). Conviene decirlo
así en el informe o quitar esa fila.
