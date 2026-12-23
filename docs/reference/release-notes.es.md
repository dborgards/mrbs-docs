# Notas de MRBS 1.14.2

[Actualización](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

## [1.14.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.2) · 2026-12-23

- [Sesiones con cookies](../operations/upgrading.md#cookie-upgrade) · MRBS
  ignora la antigua clave de firma de dominio público y vincula por defecto las
  sesiones con cookies a la dirección IP del cliente.
- Cada sesión con cookies conserva su propia fecha de caducidad. Al guardarla ya
  no se añaden filas a `variables`.
- [Multisite](../operations/multisite.md) · Indicar un único nombre de
  directorio en `site`. MRBS devuelve HTTP 403 para `.`, `..` o nombres que
  contengan `/`, `\` o un byte nulo.
- [`$auth['log_credentials']`](../operations/security.md#credentials) · De forma
  predeterminada, MRBS oculta los nombres de usuario, las contraseñas y las
  claves de restablecimiento e informes en los datos GET y POST del registro de
  errores.

## [1.14.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.1) · 2026-12-23

- [Importar un calendario por URL](../operations/upgrading.md#calendar-url) ·
  Usar la URL HTTP o HTTPS final. El nombre del servidor debe resolverse solo en
  direcciones IP públicas y el servidor web debe poder conectarse directamente.
  MRBS no sigue redirecciones.
- MRBS bloquea las redirecciones a otros sitios mediante enlaces de inicio de
  sesión manipulados.
- Los administradores de usuarios no pueden editar cuentas con un nivel de
  acceso superior al suyo.
- MRBS comprueba el permiso para editar la reserva original antes de enviar
  detalles por correo. Si se revierte la operación, descarta las notificaciones
  pendientes.
- [`$vocab_override`](../admin-guide/text-and-translations.md#calendar-messages)
  · Los mensajes de importación sobre áreas y salas nuevas y el número de
  eventos usan ahora MessageFormatter. La sintaxis de apóstrofos de ICU funciona
  también sin `intl`.

## [1.14.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.0) · 2026-12-20

- Esta versión corrige fallos de XSS en los mensajes de importación de calendarios
  y en la vista de impresión de DataTables.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)
- El método [`config`](../authentication/index.md) ya no incluye cuentas de
  ejemplo. Defina sus propios usuarios en `$auth['user']` en el archivo
  `config.inc.php`.
  [GHSA-jvcm-rprf-v8w7](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-jvcm-rprf-v8w7)
- Por defecto, la autenticación [LDAP](../authentication/ldap.md) con contraseña
  requiere LDAPS o StartTLS. Si falla StartTLS, siempre se rechaza la conexión.
  [GHSA-hrcp-5jwx-32hx](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-hrcp-5jwx-32hx) · [GHSA-xggv-4m88-cf5m](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-xggv-4m88-cf5m)
- [POP3](../authentication/external.md#pop3) con USER/PASS requiere por defecto
  una conexión cifrada.
  [GHSA-956r-34r9-jw6q](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-956r-34r9-jw6q) · [GHSA-42hc-9jg8-4w97](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42hc-9jg8-4w97)
- [SMTP](../admin-guide/email.md) con autenticación requiere TLS por defecto. Si
  `$smtp_settings['secure']` está vacío, se usa STARTTLS.
  [GHSA-4f28-36q2-hxv8](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-4f28-36q2-hxv8)
- Elimine cualquier copia antigua de `checklang.php` del directorio web. Ejecute
  [`check_language.php`](../admin-guide/text-and-translations.md) en una copia de
  prueba. Solo pueden acceder los administradores incluidos en
  `$auth['check_language_users']`.
  [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)
- Docker · `MRBS_CHECK_LANGUAGE_USERS` → `$auth['check_language_users']`
- Los límites de reserva, el número de inscritos y el restablecimiento de
  contraseñas ahora usan MessageFormatter. Los formatos antiguos de `sprintf` en
  `$vocab_override` siguen funcionando, pero generan un aviso de obsolescencia al
  recibir valores con nombre.
- Guarde `$db_login` y `$db_password` en un archivo fuera de la raíz web.
  Inclúyalo en [`config.inc.php`](../admin-guide/config-file.md) con una ruta
  absoluta.
- Guzzle 7.19.1 · Promises 2.6.2 · PSR-7 2.13.8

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