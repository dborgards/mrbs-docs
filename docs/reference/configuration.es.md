# Referencia de configuración

Esta página relaciona tareas habituales con ajustes de MRBS 1.12.2. Los valores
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

## Correo

| Tarea | Ajuste |
| --- | --- |
| Elegir backend | `$mail_settings['admin_backend']` |
| Remitente | `$mail_settings['from']` |
| Destinatarios predeterminados | `$mail_settings['recipients']` |
| Eventos de reserva | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| Conexión SMTP | `$smtp_settings` |
| Adjuntar iCalendar | `$mail_settings['icalendar']` |

## Informes y exportación

| Tarea | Ajuste |
| --- | --- |
| Intervalo predeterminado | `$default_report_days` |
| Separadores y codificación CSV | `$csv_*` |
| Claves de informes públicos | `$report_keys_enabled`, `$report_keys` |
| Áreas/salas públicas permitidas | `$report_open_areas`, `$report_open_rooms` |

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
