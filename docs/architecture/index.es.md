# Resumen de arquitectura

Esta documentación sigue las doce secciones de
[arc42](https://arc42.org/) y describe **MRBS 1.14.0**.

Es una descripción del sistema publicado, basada en el código fuente, los
esquemas de base de datos y la configuración incluida en la etiqueta
`v1.14.0`.

## El sistema de un vistazo

MRBS es una aplicación PHP renderizada en el servidor. Los controladores de
`web/` usan un arranque común, el código de `web/lib/MRBS/` y una base
MySQL/MariaDB o PostgreSQL.

```mermaid
flowchart LR
  Navegador[Navegador web] -->|HTTPS| Web[Aplicación PHP MRBS]
  Web -->|PDO| DB[(Base de datos MRBS)]
  Web -->|opcional| IdP[Proveedor de identidad]
  Web -->|opcional| Mail[Servicio de correo]
  Web -->|iCalendar| Calendario[Clientes de calendario]
```

## Secciones de arc42

1. [Introducción y objetivos](01-introduction-and-goals.md)
2. [Restricciones de arquitectura](02-constraints.md)
3. [Contexto y alcance](03-context-and-scope.md)
4. [Estrategia de solución](04-solution-strategy.md)
5. [Vista de bloques](05-building-block-view.md)
6. [Vista de ejecución](06-runtime-view.md)
7. [Vista de despliegue](07-deployment-view.md)
8. [Conceptos transversales](08-crosscutting-concepts.md)
9. [Decisiones de arquitectura](09-architecture-decisions.md)
10. [Requisitos de calidad](10-quality-requirements.md)
11. [Riesgos y deuda técnica](11-risks-and-technical-debt.md)
12. [Glosario](12-glossary.md)

## Evidencias y mantenimiento

Las principales fuentes son:

- `web/defaultincludes.inc`, para el orden del arranque compartido;
- `web/lib/MRBS/`, para los componentes de aplicación con espacio de nombres;
- `web/mrbs_auth.inc`, para la integración de autenticación y autorización;
- `tables.my.sql` y `tables.pg.sql`, para la persistencia;
- `systemdefaults.inc.php` y `areadefaults.inc.php`, para la configuración;
- [`AUTHENTICATION.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.0/AUTHENTICATION.md), [`INSTALL.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.0/INSTALL.md) y [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.0/UPGRADE.md), para la intención operativa.

Cuando cambie la arquitectura, actualice la sección de arc42 afectada en el
mismo cambio. Registre las decisiones nuevas importantes en la sección de
decisiones, en lugar de limitarse a describir el código resultante.
