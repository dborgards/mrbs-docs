# Konfigurationsreference

Denne side kortlægger almindelige opgaver til den relevante indstillingsgruppe i MRBS 1.14.2. De autoritative standardindstillinger og detaljerede kommentarer forbliver i `web/systemdefaults.inc.php` og `web/areadefaults.inc.php` fra 1.14.2-udgivelsen.

## Kerneindstillinger

| Opgave | Indstilling |
| --- | --- |
| Indstil installationens tidszone | `$timezone` |
| Vælg MySQL eller PostgreSQL | `$dbsys` |
| Konfigurer databaseadgang | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Skift tabelpræfiks | `$db_tbl_prefix` |
| Indstil grundlæggende URL-adfærd | `$url_base` og relaterede URL-indstillinger |
| Aktivér flere websteder | `$multisite` |
| OPcache | `$debug_opcache_reset = false` (`$debug`) |

[Nulstilling af adgangskode](../authentication/database.md)

Ved `db` kræver nulstilling af adgangskoder en fuld offentlig URL i `$url_base` med protokol, vært og sti. Ellers skjules linket, og anmodninger sendes tilbage til login.

## Kalender og visning

| Opgave | Indstilling |
| --- | --- |
| Standardvisning | `$default_view` |
| Ugestart | `$weekstarts` |
| Arbejdsdage | `$weekdays` |
| Minikalendere | `$display_mincals` |
| Tidslinje | `$show_timeline` |
| Dato- og tidsformater | `$datetime_formats` |
| Kiosktilstand | `$kiosk_mode_enabled` |
| ICU / `strftime` | `$force_strftime = false` |

Fjern `$clipped`. Månedsvisningen bruger stadig `$clipped_month`.

## Autentificering og adgang

| Opgave | Indstilling |
| --- | --- |
| Vælg autentificering | `$auth["type"]` |
| Vælg sessionsmetode | `$auth["session"]` |
| Afvis adgang uden login | `$auth['deny_public_access']` |
| Begræns bookinger til administratorer | `$auth['only_admin_can_book']` |
| Kræv, at administratorer følger reglerne | `$auth['admin_must_obey_policies']` |
| Konfigurer LDAP | `$ldap_*` indstillinger |
| Konfigurer SAML | `$auth['saml']` indstillinger |
| `auth_basic` | `$auth['auth_basic']['passwd_file']` |
| `ext`, `nw` | `$auth['prog']`, `$auth['params']` |
| `db` | `$auth['db']['unique_email'] = false` |
| `db` · Nulstilling af adgangskode | `$auth['db']['reset_key_expiry'] = 86400` |
| `php` | `$auth['session_php']['user_refresh_interval'] = 86400` |
| `php` | `$auth['session_php']['use_internal_php_handler'] = false` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['secret'] = ''` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['include_ip'] = true` |
| [GET / POST](../operations/security.md#credentials) | `$auth['log_credentials'] = false` |
| [`config`](../authentication/index.md) | `$auth['user'] = []` |
| [LDAP](../authentication/ldap.md) | `$ldap_host`, `$ldap_tls`, `$ldap_allow_insecure_auth = false` |
| [POP3](../authentication/external.md) | `$pop3_host`, `$pop3_port`, `$pop3_allow_insecure_auth = false` |
| [`check_language.php`](../admin-guide/text-and-translations.md) | `$auth['check_language_users'] = []`, `MRBS_CHECK_LANGUAGE_USERS` (Docker) |

Den første forespørgsel efter 24 timer opdaterer profilen. Intervallet 0 slår det fra. Med den interne PHP-håndtering krypterer MRBS ikke sessionsdata.

## E-mail

| Opgave | Indstilling |
| --- | --- |
| Vælg afsendelsesmetode | `$mail_settings['admin_backend']` |
| Afsender | `$mail_settings['from']` |
| Standardmodtagere | `$mail_settings['recipients']` |
| Bookinghændelser | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP-forbindelse | `$smtp_settings` |
| [SMTP](../admin-guide/email.md) | `$smtp_settings['secure']`, `$smtp_settings['allow_insecure_auth'] = false` |
| Vedhæft iCalendar | `$mail_settings['icalendar']` |

## Rapporter og eksport

| Opgave | Indstilling |
| --- | --- |
| Standardinterval for rapporter | `$default_report_days` |
| CSV-separatorer og kodning | `$csv_*` indstillinger |
| Offentlige rapportnøgler | `$report_keys_enabled`, `$report_keys` |
| Tilladelsesliste for offentlige områder/lokaler | `$report_open_areas`, `$report_open_rooms` |
| `report.php` · GET | `$report_unauthenticated_get_enabled = false` |

## Områdestandarder

`web/areadefaults.inc.php` indeholder nye områdestandarder for:

- tids- eller periodetilstand;
- opløsning og åbningstider;
- grænser for frister og varighed;
- brugsgrænser;
- privatliv;
- godkendelse, påmindelser og bekræftelse;
- registrering; og
- bookingtyper.

Konfigurer eksisterende områder via webgrænsefladen.

[Bookingregler](../admin-guide/booking-policies.md) · `$exempt_types`
