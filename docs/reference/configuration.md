# Configuration reference

This page maps common tasks to the relevant setting group in MRBS 1.14.2.
The authoritative defaults and detailed comments remain in
`web/systemdefaults.inc.php` and `web/areadefaults.inc.php` from the 1.14.2
release.

## Core settings

| Task | Setting |
| --- | --- |
| Set the installation timezone | `$timezone` |
| Select MySQL or PostgreSQL | `$dbsys` |
| Configure database access | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Change table prefix | `$db_tbl_prefix` |
| Set base URL behavior | `$url_base` and related URL settings |
| Enable multisite | `$multisite` |
| OPcache | `$debug_opcache_reset = false` (`$debug`) |

[Password reset](../authentication/database.md)

With `db`, password reset requires the full public URL in `$url_base`, including
scheme, host and installation path. Otherwise the login form hides the link and
reset requests return to login.

## Calendar and display

| Task | Setting |
| --- | --- |
| Default view | `$default_view` |
| Week start | `$weekstarts` |
| Working weekdays | `$weekdays` |
| Mini calendars | `$display_mincals` |
| Timeline | `$show_timeline` |
| Date and time formats | `$datetime_formats` |
| Kiosk mode | `$kiosk_mode_enabled` |
| ICU / `strftime` | `$force_strftime = false` |

Remove `$clipped`. The monthly view still uses `$clipped_month`.

## Authentication and access

| Task | Setting |
| --- | --- |
| Select authentication | `$auth["type"]` |
| Select session method | `$auth["session"]` |
| Deny signed-out access | `$auth['deny_public_access']` |
| Restrict booking to admins | `$auth['only_admin_can_book']` |
| Require admins to obey policy | `$auth['admin_must_obey_policies']` |
| Configure LDAP | `$ldap_*` settings |
| Configure SAML | `$auth['saml']` settings |
| `auth_basic` | `$auth['auth_basic']['passwd_file']` |
| `ext`, `nw` | `$auth['prog']`, `$auth['params']` |
| `db` | `$auth['db']['unique_email'] = false` |
| `db` · Password reset | `$auth['db']['reset_key_expiry'] = 86400` |
| `php` | `$auth['session_php']['user_refresh_interval'] = 86400` |
| `php` | `$auth['session_php']['use_internal_php_handler'] = false` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['secret'] = ''` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['include_ip'] = true` |
| [GET / POST](../operations/security.md#credentials) | `$auth['log_credentials'] = false` |
| [`config`](../authentication/index.md) | `$auth['user'] = []` |
| [LDAP](../authentication/ldap.md) | `$ldap_host`, `$ldap_tls`, `$ldap_allow_insecure_auth = false` |
| [POP3](../authentication/external.md) | `$pop3_host`, `$pop3_port`, `$pop3_allow_insecure_auth = false` |
| [`check_language.php`](../admin-guide/text-and-translations.md) | `$auth['check_language_users'] = []`, `MRBS_CHECK_LANGUAGE_USERS` (Docker) |

By default, the next request after 24 hours refreshes the user profile. Set the
interval to 0 to disable this check. The internal PHP handler stores sessions
without MRBS encryption.

## Email

| Task | Setting |
| --- | --- |
| Select backend | `$mail_settings['admin_backend']` |
| Sender | `$mail_settings['from']` |
| Default recipients | `$mail_settings['recipients']` |
| Booking events | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP connection | `$smtp_settings` |
| [SMTP](../admin-guide/email.md) | `$smtp_settings['secure']`, `$smtp_settings['allow_insecure_auth'] = false` |
| Attach iCalendar | `$mail_settings['icalendar']` |

## Reports and export

| Task | Setting |
| --- | --- |
| Default report range | `$default_report_days` |
| CSV separators and encoding | `$csv_*` settings |
| Public report keys | `$report_keys_enabled`, `$report_keys` |
| Public area/room allowlist | `$report_open_areas`, `$report_open_rooms` |
| `report.php` · GET | `$report_unauthenticated_get_enabled = false` |

## Area defaults

`web/areadefaults.inc.php` contains new-area defaults for:

- time or period mode;
- resolution and opening hours;
- advance and duration limits;
- usage limits;
- privacy;
- approval, reminders, and confirmation;
- registration; and
- booking types.

Configure existing areas through the web interface.

[Booking policies](../admin-guide/booking-policies.md) · `$exempt_types`
