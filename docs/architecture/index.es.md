# Resumen de arquitectura

Esta documentación sigue las doce secciones de
[arc42](https://arc42.org/) y describe **MRBS 1.12.2**.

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

Las secciones cubren objetivos, restricciones, contexto, estrategia, bloques,
ejecución, despliegue, conceptos transversales, decisiones, calidad, riesgos y
glosario. La descripción se deriva del código, esquemas y configuración del tag
`v1.12.2`.
