---
hide:
  - navigation
  - toc
---

# Reservas de salas sin agenda de papel

MRBS es una aplicación web libre para reservar salas de reuniones y otros
recursos compartidos. Este manual corresponde a **MRBS 1.12.2**.

<div class="grid cards" markdown>

-   :material-rocket-launch-outline:{ .lg .middle } **Instalar MRBS**

    ---

    Preparar PHP y la base de datos, instalar la aplicación y completar la
    configuración inicial.

    [:octicons-arrow-right-24: Primeros pasos](getting-started/requirements.md)

-   :material-calendar-edit:{ .lg .middle } **Usar el calendario**

    ---

    Buscar una sala, crear reservas y gestionar eventos periódicos.

    [:octicons-arrow-right-24: Guía del usuario](user-guide/calendar.md)

-   :material-shield-account-outline:{ .lg .middle } **Administrar MRBS**

    ---

    Configurar áreas, salas, usuarios, autenticación, correo y políticas.

    [:octicons-arrow-right-24: Guía de administración](admin-guide/areas-and-rooms.md)

-   :material-server-security:{ .lg .middle } **Operar con seguridad**

    ---

    Preparar actualizaciones, proteger la instalación y resolver problemas.

    [:octicons-arrow-right-24: Operaciones](operations/security.md)

</div>

## Elegir un recorrido

=== "Instalación nueva"

    1. Revisar los [requisitos](getting-started/requirements.md).
    2. Seguir la [instalación](getting-started/installation.md).
    3. Completar la [configuración inicial](getting-started/first-setup.md).

=== "Instalación existente"

    1. Leer la [guía de actualización](operations/upgrading.md).
    2. Respaldar la base de datos y la configuración.
    3. Consultar las [notas de la versión](reference/release-notes.md).

=== "Necesita configurar"

    Empiece por el [resumen de configuración](admin-guide/configuration.md) y
    use después la [referencia](reference/configuration.md).

!!! info "Manual vinculado a una versión"

    Este manual describe MRBS 1.12.2. La rama de desarrollo y versiones
    anteriores pueden diferir.

## Qué ofrece MRBS

- Vistas de día, semana, mes y año
- Reservas periódicas flexibles
- Prevención de conflictos y políticas configurables
- Compatibilidad con MySQL y PostgreSQL
- Varios backends y niveles de acceso
- Correo, informes y exportación de calendario
- Varios idiomas y configuración por área

MRBS se distribuye bajo GNU GPL. Código, descargas y seguimiento están en el
[proyecto MRBS en GitHub](https://github.com/meeting-room-booking-system/mrbs-code).
