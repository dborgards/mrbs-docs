# Notas de MRBS 1.12.2

MRBS 1.12.2 se publicó el 26 de mayo de 2026. Este manual corresponde a esa
versión.

## Seguridad

Incluye:

- prevención de redirecciones abiertas;
- correcciones de posibles redirecciones en varias rutas;
- una corrección del quiosco, CVE-2026-46688; y
- una corrección de falsificación de solicitudes en importación,
  CVE-2026-46382.

## Compatibilidad y mantenimiento

Cambios destacados:

- compatibilidad con PHP 8.5;
- mejor detección de controladores PDO ausentes;
- recomendación de `intl` y `mbstring`;
- actualizaciones de PHPMailer;
- mejoras de idioma y configuración regional; y
- actualización de datos URL de zonas horarias.

## Mejoras funcionales

Se añade o mejora:

- componentes iCalendar;
- importación y exportación de campos personalizados;
- valores predeterminados en entradas nuevas;
- ordenación de usuarios sin distinguir mayúsculas;
- políticas de reserva para administradores; y
- comportamiento del quiosco en multisitio.

El historial completo está en `NEWS` de MRBS 1.12.2.

!!! note

    Estas notas no sustituyen el
    [procedimiento de actualización](../operations/upgrading.md) ni la revisión
    de la configuración local.
