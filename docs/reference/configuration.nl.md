# Configuratiereferentie

Deze pagina wijst algemene taken toe aan de relevante instellingengroep in MRBS 1.14.2. De gezaghebbende standaardwaarden en gedetailleerde opmerkingen blijven in `web/systemdefaults.inc.php` en `web/areadefaults.inc.php` uit release 1.14.2.

## Kerninstellingen

| Taak | Instelling |
| --- | --- |
| Stel de installatietijdzone in | `$timezone` |
| Selecteer MySQL of PostgreSQL | `$dbsys` |
| Configureer databasetoegang | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Wijzig het tabelvoorvoegsel | `$db_tbl_prefix` |
| Basis-URL-gedrag instellen | `$url_base` en gerelateerde URL-instellingen |
| Multisite inschakelen | `$multisite` |
| OPcache | `$debug_opcache_reset = false` (`$debug`) |

[Wachtwoord opnieuw instellen](../authentication/database.md)

Bij `db` vereist wachtwoordherstel de volledige openbare URL in `$url_base`, inclusief protocol, host en pad. Anders verdwijnt de link en gaan aanvragen terug naar de aanmeldpagina.

## Kalender en display

| Taak | Instelling |
| --- | --- |
| Standaardweergave | `$default_view` |
| Weekstart | `$weekstarts` |
| Doordeweekse dagen werken | `$weekdays` |
| Mini-kalenders | `$display_mincals` |
| Tijdlijn | `$show_timeline` |
| Datum- en tijdformaten | `$datetime_formats` |
| Kioskmodus | `$kiosk_mode_enabled` |
| ICU / `strftime` | `$force_strftime = false` |

Verwijder `$clipped`. De maandweergave gebruikt nog steeds `$clipped_month`.

## Authenticatie en toegang

| Taak | Instelling |
| --- | --- |
| Selecteer authenticatie | `$auth["type"]` |
| Selecteer sessiemethode | `$auth["session"]` |
| Uitgelogde toegang weigeren | `$auth['deny_public_access']` |
| Beperk boeking tot beheerders | `$auth['only_admin_can_book']` |
| Vereisen dat beheerders het beleid naleven | `$auth['admin_must_obey_policies']` |
| Configureer LDAP | `$ldap_*` instellingen |
| Configureer SAML | `$auth['saml']` instellingen |
| `auth_basic` | `$auth['auth_basic']['passwd_file']` |
| `ext`, `nw` | `$auth['prog']`, `$auth['params']` |
| `db` | `$auth['db']['unique_email'] = false` |
| `db` · Wachtwoord opnieuw instellen | `$auth['db']['reset_key_expiry'] = 86400` |
| `php` | `$auth['session_php']['user_refresh_interval'] = 86400` |
| `php` | `$auth['session_php']['use_internal_php_handler'] = false` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['secret'] = ''` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['include_ip'] = true` |
| [GET / POST](../operations/security.md#credentials) | `$auth['log_credentials'] = false` |
| [`config`](../authentication/index.md) | `$auth['user'] = []` |
| [LDAP](../authentication/ldap.md) | `$ldap_host`, `$ldap_tls`, `$ldap_allow_insecure_auth = false` |
| [POP3](../authentication/external.md) | `$pop3_host`, `$pop3_port`, `$pop3_allow_insecure_auth = false` |
| [`check_language.php`](../admin-guide/text-and-translations.md) | `$auth['check_language_users'] = []`, `MRBS_CHECK_LANGUAGE_USERS` (Docker) |

Het eerste verzoek na 24 uur vernieuwt het profiel. Interval 0 schakelt dit uit. Met de interne PHP-handler versleutelt MRBS de sessiegegevens niet.

## E-mail

| Taak | Instelling |
| --- | --- |
| Selecteer verzendmethode | `$mail_settings['admin_backend']` |
| Afzender | `$mail_settings['from']` |
| Standaardontvangers | `$mail_settings['recipients']` |
| Evenementen boeken | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP-verbinding | `$smtp_settings` |
| [SMTP](../admin-guide/email.md) | `$smtp_settings['secure']`, `$smtp_settings['allow_insecure_auth'] = false` |
| Voeg iCalendar toe | `$mail_settings['icalendar']` |

## Rapporten en exporteren

| Taak | Instelling |
| --- | --- |
| Standaardrapportbereik | `$default_report_days` |
| CSV-scheidingstekens en codering | `$csv_*` instellingen |
| Sleutels voor openbare rapporten | `$report_keys_enabled`, `$report_keys` |
| Toelatingslijst voor openbare ruimtes/ruimtes | `$report_open_areas`, `$report_open_rooms` |
| `report.php` · GET | `$report_unauthenticated_get_enabled = false` |

## Standaardwaarden voor gebouw

`web/areadefaults.inc.php` bevat standaardwaarden voor nieuwe gebouwen voor:

- tijd- of periodemodus;
- resolutie en openingstijden;
- voorschot- en looptijdlimieten;
- gebruikslimieten;
- privacy;
- goedkeuring, herinneringen en bevestiging;
- registratie; en
- boekingstypes.

Configureer bestaande gebouwen via de webinterface.

[Boekingsbeleid](../admin-guide/booking-policies.md) · `$exempt_types`
