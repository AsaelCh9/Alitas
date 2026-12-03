# 🍗 WINGS. — Sistema Web de Venta y Administración de Alitas

Aplicación web desarrollada con **Django 5.2**, **SQLite** y **Tailwind CSS** bajo la metodología ágil **Scrum** (5 Sprints), que permite a los clientes explorar el menú con búsqueda y filtros, gestionar su carrito de compras persistente en base de datos y a los administradores controlar inventario, categorías y estadísticas en tiempo real.

---

## 📋 Gestión Ágil del Proyecto (Scrum & GitHub Projects)

* **Tablero Kanban:** Configurado con columnas `Todo`, `In Progress` y `Done`.
* **Campos Personalizados en GitHub Projects:**
  * `Sprint` (*Iteration* — duración de 5 días por iteración)
  * `Estimación` (*Number* — puntos de historia)
  * `Prioridad` (*Single select* — Alta, Media, Baja)
  * `Estado` (*Status* — Todo, In Progress, Done)

### 📌 Backlog de Actividades — Sprint 4 (Carrito Persistente en BD)

| Actividad | Descripción Breve | Responsable | Prioridad | Estimación | Estado |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **Modelos del carrito** | Creación de `Carrito` e `ItemCarrito` vinculados a `User` | Integrante 1 | Alta | 3 pts | Done |
| **Agregar productos** | Botón en catálogo validando disponibilidad y stock | Integrante 1 | Alta | 3 pts | Done |
| **Actualizar cantidades** | Incremento/decremento (`+`/`-`) validado en servidor | Integrante 2 | Media | 3 pts | Done |
| **Eliminar artículos** | Eliminación individual con confirmación y recálculo | Integrante 2 | Media | 2 pts | Done |
| **Cálculo de totales** | Propiedades `@property` en Django para subtotal y total | Integrante 3 | Alta | 3 pts | Done |
| **Persistencia en BD** | Almacenamiento permanente en SQLite al cerrar sesión | Integrante 3 | Alta | 3 pts | Done |
| **Seguridad por usuario** | Protección `@login_required`, CSRF y filtrado por usuario | Integrante 1 | Alta | 3 pts | Done |

---

## 📉 Gráficas Burndown (Insights & Seguimiento)

### 1. Gráfica Burndown — Sprint 4 (20 Puntos de Historia / 5 Días)

```mermaid
xychart-beta
    title "Burndown Chart - Sprint 4: Carrito Persistente (WINGS.)"
    x-axis ["Día 1", "Día 2", "Día 3", "Día 4", "Día 5"]
    y-axis "Puntos de Historia Pendientes" 0 --> 20
    line "Trabajo Ideal" [20, 15, 10, 5, 0]
    line "Trabajo Real" [20, 17, 11, 4, 0]
xychart-beta
    title "Burndown Chart Global - Proyecto WINGS. (86 Horas Totales)"
    x-axis ["Inicio", "Sprint 1", "Sprint 2", "Sprint 3", "Sprint 4", "Sprint 5"]
    y-axis "Horas de Desarrollo" 0 --> 86
    line "Horas Pendientes" [86, 61, 48, 24, 12, 0]
    line "Horas Hechas" [0, 25, 38, 62, 74, 86]
