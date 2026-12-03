## 📉 Gráficas Burndown (Insights & Seguimiento)

### 1. Gráfica Burndown — Sprint 4 (20 Puntos de Historia / 5 Días)

```mermaid
xychart-beta
    title "Burndown Chart - Sprint 4: Carrito Persistente (WINGS.)"
    x-axis ["Día 1", "Día 2", "Día 3", "Día 4", "Día 5"]
    y-axis "Puntos de Historia Pendientes" 0 --> 20
    line "Trabajo Ideal" [20, 15, 10, 5, 0]
    line "Trabajo Real" [20, 17, 11, 4, 0]
```

### 2. Gráfica Burndown Global — Proyecto Completo (Sprints 1 al 5)

```mermaid
xychart-beta
    title "Burndown Chart Global - Proyecto WINGS. (86 Horas Totales)"
    x-axis ["Inicio", "Sprint 1", "Sprint 2", "Sprint 3", "Sprint 4", "Sprint 5"]
    y-axis "Horas de Desarrollo" 0 --> 86
    line "Horas Pendientes" [86, 61, 48, 24, 12, 0]
    line "Horas Hechas" [0, 25, 38, 62, 74, 86]
```

---

## 🚀 Funcionalidades Implementadas por Sprint

* **Sprint 1 — Arquitectura y Base de Datos:** Configuración de Django 5.2, repositorio GitHub, tablero Kanban y modelos relacionales (`Categoria`, `Producto`, `Pedido`).
* **Sprint 2 — Autenticación y Catálogo:** Registro, inicio y cierre de sesión con protección de rutas e interfaz minimalista en Tailwind CSS.
* **Sprint 3 — CRUD Administrativo y Roles:** Gestión completa de productos y categorías con control de acceso (`is_staff`) y panel inicial.
* **Sprint 4 — Carrito de Compras Persistente:** Modelos `Carrito` e `ItemCarrito` en base de datos, actualización de cantidades, eliminación con confirmación, cálculo en servidor y aislamiento por usuario autenticado.
* **Sprint 5 — Optimización, Búsqueda y Dashboard Estadístico:**
  * Búsqueda por nombre/descripción combinada con filtro por categoría y botón de limpieza.
  * Paginación conservando parámetros de búsqueda y filtro activos.
  * Dashboard administrativo con 6 tarjetas estadísticas en tiempo real y alertas de inventario.
  * Optimización ORM (`select_related`, `aggregate`, `Count`, `Sum`, `Q`, `F`) y capa auxiliar `services.py`.
  * Validación estricta de stock y descuento automático de inventario mediante `@transaction.atomic`.

---

## 🛠️ Instalación y Ejecución Local

```bash
# 1. Clonar el repositorio
git clone https://github.com/AsaelCh9/Alitas.git
cd Alitas

# 2. Crear y activar entorno virtual
python3 -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate

# 3. Instalar dependencias
pip install django pillow

# 4. Aplicar migraciones y ejecutar servidor
python3 manage.py makemigrations
python3 manage.py migrate
python3 manage.py runserver
```

---

## 👥 Integrantes del Equipo (Grupo 3DV)

* **[Asael Diaz Chavelas]**
* **[Alexander Montenegro Gonzalez]**
* **[Melanie Maite Dominguez Perez]**
* **[Nicole Abigail Palomares Casillas]**
