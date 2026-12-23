# Referencia de configuración

Esta página relaciona tareas habituales con ajustes de MRBS 1.14.2. Los valores
y comentarios autorizados siguen en `web/systemdefaults.inc.php` y
`web/areadefaults.inc.php` de esa versión.

## Ajustes principales

| Tarea | Ajuste |
| --- | --- |
| Zona horaria | `$timezone` |
| MySQL o PostgreSQL | `$dbsys` |
| Acceso a base | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Prefijo de tablas | `$db_tbl_prefix` |
| URL base | `$url_base` y ajustes relacionados |
| Activar multisitio | `$multisite` |
| OPcache | `$debug_opcache_reset = false` (`$debug`) |

[Restablecer contraseña](../authentication/database.md)

Con `db`, para restablecer la contraseña se necesita la URL pública completa en
`$url_base`, incluidos el protocolo, el servidor y la ruta de instalación. De lo
contrario, se oculta el enlace y la solicitud vuelve al inicio de sesión.

## Calendario y presentación

| Tarea | Ajuste |
| --- | --- |
| Vista predeterminada | `$default_view` |
| Inicio de semana | `$weekstarts` |
| Días laborables | `$weekdays` |
| Minicalendarios | `$display_mincals` |
| Línea temporal | `$show_timeline` |
| Formatos de fecha y hora | `$datetime_formats` |
| Modo quiosco | `$kiosk_mode_enabled` |
| ICU / `strftime` | `$force_strftime = false` |

Eliminar `$clipped`. La vista mensual sigue usando `$clipped_month`.

## Autenticación y acceso

| Tarea | Ajuste |
| --- | --- |
| Elegir autenticación | `$auth["type"]` |
| Elegir sesión | `$auth["session"]` |
| Denegar acceso sin sesión | `$auth['deny_public_access']` |
| Reservas solo para admins | `$auth['only_admin_can_book']` |
| Aplicar políticas a admins | `$auth['admin_must_obey_policies']` |
| Configurar LDAP | `$ldap_*` |
| Configurar SAML | `$auth['saml']` |
| `auth_basic` | `$auth['auth_basic']['passwd_file']` |
| `ext`, `nw` | `$auth['prog']`, `$auth['params']` |
| `db` | `$auth['db']['unique_email'] = false` |
| `db` · Restablecer contraseña | `$auth['db']['reset_key_expiry'] = 86400` |
| `php` | `$auth['session_php']['user_refresh_interval'] = 86400` |
| `php` | `$auth['session_php']['use_internal_php_handler'] = false` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['secret'] = ''` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['include_ip'] = true` |
| [GET / POST](../operations/security.md#credentials) | `$auth['log_credentials'] = false` |
| [`config`](../authentication/index.md) | `$auth['user'] = []` |
| [LDAP](../authentication/ldap.md) | `$ldap_host`, `$ldap_tls`, `$ldap_allow_insecure_auth = false` |
| [POP3](../authentication/external.md) | `$pop3_host`, `$pop3_port`, `$pop3_allow_insecure_auth = false` |
| [`check_language.php`](../admin-guide/text-and-translations.md) | `$auth['check_language_users'] = []`, `MRBS_CHECK_LANGUAGE_USERS` (Docker) |

De forma predeterminada, la primera solicitud después de 24 horas actualiza el
perfil. El intervalo 0 desactiva la comprobación. Con el gestor interno de PHP,
MRBS no cifra las sesiones.

## Correo

| Tarea | Ajuste |
| --- | --- |
| Elegir backend | `$mail_settings['admin_backend']` |
| Remitente | `$mail_settings['from']` |
| Destinatarios predeterminados | `$mail_settings['recipients']` |
| Eventos de reserva | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| Conexión SMTP | `$smtp_settings` |
| [SMTP](../admin-guide/email.md) | `$smtp_settings['secure']`, `$smtp_settings['allow_insecure_auth'] = false` |
| Adjuntar iCalendar | `$mail_settings['icalendar']` |

## Informes y exportación

| Tarea | Ajuste |
| --- | --- |
| Intervalo predeterminado | `$default_report_days` |
| Separadores y codificación CSV | `$csv_*` |
| Claves de informes públicos | `$report_keys_enabled`, `$report_keys` |
| Áreas/salas públicas permitidas | `$report_open_areas`, `$report_open_rooms` |
| `report.php` · GET | `$report_unauthenticated_get_enabled = false` |

## Valores de áreas nuevas

`web/areadefaults.inc.php` contiene:

- modo horario o periodos;
- resolución y apertura;
- antelación y duración;
- límites de uso;
- privacidad;
- aprobación, recordatorios y confirmación;
- inscripción; y
- tipos de reserva.

Configure las áreas existentes desde la interfaz web.

[Políticas de reserva](../admin-guide/booking-policies.md) · `$exempt_types`
