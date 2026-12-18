# Notas de MRBS 1.13.3

[Actualización](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/UPGRADE.md)

## [1.13.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.3) · 2026-12-12

- Al importar calendarios, MRBS escapa los nombres de archivo antes de mostrarlos
  para evitar la inyección de scripts (XSS).
  [GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp)
- Una transacción de base de datos impide que dos solicitudes simultáneas reserven
  la misma sala a la misma hora.
- El formulario vuelve a comprobar la duración máxima al cambiar el tipo de reserva.
  Definir por separado las excepciones para horas y períodos.
- Se pueden volver a renombrar salas con PostgreSQL. Los errores de área muestran
  correctamente los caracteres especiales.
  [#4097](https://github.com/meeting-room-booking-system/mrbs-code/issues/4097)
- PHPMailer 7.5.0 · DataTables 3.1.6 · Buttons 4.1.4
- Los mensajes de duración máxima usan plurales locales. Las traducciones de las
  tablas siguen BCP 47. Las guías de instalación y autenticación y el historial de
  versiones están en Markdown.

## [1.13.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.2) · 2026-11-28

- NetWare (`nw`) · El programa externo recibe el usuario como un solo argumento.
  [GHSA-r36v-wm3p-29q6](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r36v-wm3p-29q6)
- POP3 · Tras reconectar se comprueba el saludo del servidor y se rechazan los
  saltos de línea en las credenciales.
  [GHSA-r4hh-fv49-vh6c](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r4hh-fv49-vh6c)
- Con `ext` y `nw`, pasar los argumentos que contienen espacios en un array. Las
  cadenas se dividen por espacios en blanco aunque se usen comillas.
- Eliminar `$clipped`. La vista mensual sigue usando `$clipped_month`.
- El recordatorio de una sesión actualiza la serie correcta y sus reservas. Se puede
  volver al formulario tras un conflicto aunque falte en la base un campo
  obligatorio configurado.

## [1.13.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.1) · 2026-11-21

- Las duraciones y reservas pendientes usan MessageFormatter.
  [Conservar los marcadores](../admin-guide/text-and-translations.md)
- [`$auth['session_php']['use_internal_php_handler']`](../admin-guide/config-file.md)
  permite usar el gestor interno de sesiones. Se mantiene el gestor de base de datos
  por defecto cuando está disponible.
- Vuelven a funcionar la búsqueda, la paginación y el borrado en bloque de informes.
  El código QR del quiosco usa la ruta correcta. Al copiar direcciones de correo se
  eliminan los duplicados.

## [1.13.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.0) · 2026-11-12

- Con `db`, para restablecer la contraseña se necesita la URL pública completa en
  `$url_base`, incluidos el protocolo, el servidor y la ruta de instalación. De lo
  contrario, se oculta el enlace y la solicitud vuelve al inicio de sesión.
  [GHSA-73cv-hx7f-9v27](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-73cv-hx7f-9v27)
- Al exportar a CSV se antepone un apóstrofo a los textos que empiezan por `=`, `+`,
  `-`, `@`, `TAB`, `CR`. Los números no cambian. Comprobar las importaciones
  posteriores.
  [GHSA-9rvp-v4ff-wpwr](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-9rvp-v4ff-wpwr)
- Solo los administradores de reservas pueden pedir más información. Los usuarios
  normales solo pueden enviar recordatorios a los administradores sobre sus propias
  reservas.
  [GHSA-rgxh-mqpj-353h](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rgxh-mqpj-353h)
- LDAP · Se escapan por separado los valores de filtros y nombres distinguidos con
  `ldap_escape()`.
  [GHSA-r543-f38c-cq6v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r543-f38c-cq6v)

## [1.12.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.12.3) · 2026-11-07

- `ext` pasa los argumentos por separado. En Windows, comprobar la versión mínima de
  la rama utilizada.
  [GHSA-m25x-gcj8-36f9](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-m25x-gcj8-36f9)
- XSS · Se escapan las claves de idioma desconocidas antes de mostrarlas.
  [GHSA-5wqw-q7gh-j65v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-5wqw-q7gh-j65v)
- [`$auth['db']['unique_email']`](../authentication/database.md) permite exigir
  direcciones de correo únicas.
- [`$auth['session_php']['user_refresh_interval']`](../admin-guide/config-file.md)
  controla la actualización del perfil. Si cambia el nivel de acceso, se renueva el
  identificador de sesión.