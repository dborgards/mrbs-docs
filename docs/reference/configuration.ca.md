# Referència de configuració

Aquesta pàgina relaciona les tasques habituals amb els grups de configuració corresponents d'MRBS 1.14.2. Els valors predeterminats i els comentaris detallats de la versió es troben a `web/systemdefaults.inc.php` i `web/areadefaults.inc.php`.

## Configuració bàsica

| Tasca | Configuració |
| --- | --- |
| Establir la zona horària de la instal·lació | `$timezone` |
| Seleccioneu MySQL o PostgreSQL | `$dbsys` |
| Configurar l'accés a la base de dades | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Canviar el prefix de les taules | `$db_tbl_prefix` |
| Establir el comportament de l'URL base | `$url_base` i els paràmetres d'URL relacionats |
| Habilitar el mode multilloc | `$multisite` |
| OPcache | `$debug_opcache_reset = false` (`$debug`) |

[Restableix la contrasenya](../authentication/database.md)

Amb `db`, restablir la contrasenya requereix l’URL públic complet a `$url_base`, amb protocol, servidor i camí. Si falta, s’amaga l’enllaç i les sol·licituds tornen a l’inici de sessió.

## Calendari i visualització

| Tasca | Configuració |
| --- | --- |
| Vista per defecte | `$default_view` |
| Inici de setmana | `$weekstarts` |
| Treballar els dies laborables | `$weekdays` |
| Mini calendaris | `$display_mincals` |
| Cronologia | `$show_timeline` |
| Formats de data i hora | `$datetime_formats` |
| Mode quiosc | `$kiosk_mode_enabled` |
| ICU / `strftime` | `$force_strftime = false` |

Suprimiu `$clipped`. La vista mensual encara fa servir `$clipped_month`.

## Autenticació i accés

| Tasca | Configuració |
| --- | --- |
| Seleccioneu autenticació | `$auth["type"]` |
| Seleccioneu el mètode de sessió | `$auth["session"]` |
| Denegar l'accés sense iniciar sessió | `$auth['deny_public_access']` |
| Restringir les reserves als administradors | `$auth['only_admin_can_book']` |
| Exigir que els administradors compleixin la política | `$auth['admin_must_obey_policies']` |
| Configurar LDAP | Paràmetres `$ldap_*` |
| Configurar SAML | Paràmetres `$auth['saml']` |
| `auth_basic` | `$auth['auth_basic']['passwd_file']` |
| `ext`, `nw` | `$auth['prog']`, `$auth['params']` |
| `db` | `$auth['db']['unique_email'] = false` |
| `db` · Restableix la contrasenya | `$auth['db']['reset_key_expiry'] = 86400` |
| `php` | `$auth['session_php']['user_refresh_interval'] = 86400` |
| `php` | `$auth['session_php']['use_internal_php_handler'] = false` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['secret'] = ''` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['include_ip'] = true` |
| [GET / POST](../operations/security.md#credentials) | `$auth['log_credentials'] = false` |
| [`config`](../authentication/index.md) | `$auth['user'] = []` |
| [LDAP](../authentication/ldap.md) | `$ldap_host`, `$ldap_tls`, `$ldap_allow_insecure_auth = false` |
| [POP3](../authentication/external.md) | `$pop3_host`, `$pop3_port`, `$pop3_allow_insecure_auth = false` |
| [`check_language.php`](../admin-guide/text-and-translations.md) | `$auth['check_language_users'] = []`, `MRBS_CHECK_LANGUAGE_USERS` (Docker) |

La primera petició després de 24 hores actualitza el perfil. L’interval 0 ho desactiva. Amb el gestor intern de PHP, MRBS no xifra les sessions.

## Correu electrònic

| Tasca | Configuració |
| --- | --- |
| Seleccionar el sistema d'enviament | `$mail_settings['admin_backend']` |
| Remitent | `$mail_settings['from']` |
| Destinataris per defecte | `$mail_settings['recipients']` |
| Esdeveniments de reserva | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| Connexió SMTP | `$smtp_settings` |
| [SMTP](../admin-guide/email.md) | `$smtp_settings['secure']`, `$smtp_settings['allow_insecure_auth'] = false` |
| Adjunta iCalendar | `$mail_settings['icalendar']` |

## Informes i exportació

| Tasca | Configuració |
| --- | --- |
| Interval d'informe predeterminat | `$default_report_days` |
| Separadors CSV i codificació | `$csv_*` configuracions |
| Claus d'informe públic | `$report_keys_enabled`, `$report_keys` |
| Llista d'àrees i aules públiques | `$report_open_areas`, `$report_open_rooms` |
| `report.php` · GET | `$report_unauthenticated_get_enabled = false` |

## Valors predeterminats de l'àrea

`web/areadefaults.inc.php` conté els valors predeterminats d'àrea nova per a:

- mode de temps o període;
- resolució i horari d'obertura;
- límits d'avançament i durada;
- límits d'ús;
- privadesa;
- aprovació, recordatoris i confirmació;
- registre; i
- tipus de reserva.

Configureu les àrees existents mitjançant la interfície web.

[Polítiques de reserves](../admin-guide/booking-policies.md) · `$exempt_types`
