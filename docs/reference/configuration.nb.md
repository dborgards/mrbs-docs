# Konfigurasjonsreferanse

Denne siden kartlegger vanlige oppgaver til den relevante innstillingsgruppen i MRBS 1.14.2. De autoritative standardinnstillingene og de detaljerte kommentarene forblir i `web/systemdefaults.inc.php` og `web/areadefaults.inc.php` fra 1.14.2-utgivelsen.

## Kjerneinnstillinger

| Oppgave | Innstilling |
| --- | --- |
| Still inn installasjonstidssonen | `$timezone` |
| Velg MySQL eller PostgreSQL | `$dbsys` |
| Konfigurer databasetilgang | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Endre tabellprefiks | `$db_tbl_prefix` |
| Angi grunnleggende URL-atferd | `$url_base` og relaterte URL-innstillinger |
| Aktiver multisite | `$multisite` |
| OPcache | `$debug_opcache_reset = false` (`$debug`) |

[Tilbakestill passord](../authentication/database.md)

Med `db` krever tilbakestilling av passord en fullstendig offentlig URL i `$url_base` med protokoll, vert og sti. Ellers skjules lenken og forespørsler sendes tilbake til innlogging.

## Kalender og display

| Oppgave | Innstilling |
| --- | --- |
| Standardvisning | `$default_view` |
| Ukestart | `$weekstarts` |
| Arbeider hverdager | `$weekdays` |
| Mini-kalendere | `$display_mincals` |
| Tidslinje | `$show_timeline` |
| Dato- og klokkeslettformater | `$datetime_formats` |
| Kioskmodus | `$kiosk_mode_enabled` |
| ICU / `strftime` | `$force_strftime = false` |

Fjern `$clipped`. Månedsvisningen bruker fortsatt `$clipped_month`.

## Autentisering og tilgang

| Oppgave | Innstilling |
| --- | --- |
| Velg autentisering | `$auth["type"]` |
| Velg øktmetode | `$auth["session"]` |
| Nekt avlogget tilgang | `$auth['deny_public_access']` |
| Begrens bestilling til administratorer | `$auth['only_admin_can_book']` |
| Krev at administratorer følger retningslinjene | `$auth['admin_must_obey_policies']` |
| Konfigurer LDAP | `$ldap_*` innstillinger |
| Konfigurer SAML | `$auth['saml']` innstillinger |
| `auth_basic` | `$auth['auth_basic']['passwd_file']` |
| `ext`, `nw` | `$auth['prog']`, `$auth['params']` |
| `db` | `$auth['db']['unique_email'] = false` |
| `db` · Tilbakestill passord | `$auth['db']['reset_key_expiry'] = 86400` |
| `php` | `$auth['session_php']['user_refresh_interval'] = 86400` |
| `php` | `$auth['session_php']['use_internal_php_handler'] = false` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['secret'] = ''` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['include_ip'] = true` |
| [GET / POST](../operations/security.md#credentials) | `$auth['log_credentials'] = false` |
| [`config`](../authentication/index.md) | `$auth['user'] = []` |
| [LDAP](../authentication/ldap.md) | `$ldap_host`, `$ldap_tls`, `$ldap_allow_insecure_auth = false` |
| [POP3](../authentication/external.md) | `$pop3_host`, `$pop3_port`, `$pop3_allow_insecure_auth = false` |
| [`check_language.php`](../admin-guide/text-and-translations.md) | `$auth['check_language_users'] = []`, `MRBS_CHECK_LANGUAGE_USERS` (Docker) |

Første forespørsel etter 24 timer oppdaterer profilen. Intervallet 0 slår av kontrollen. Med den interne PHP-behandleren krypterer ikke MRBS øktdata.

## E-post

| Oppgave | Innstilling |
| --- | --- |
| Velg sendemetode | `$mail_settings['admin_backend']` |
| Avsender | `$mail_settings['from']` |
| Standard mottakere | `$mail_settings['recipients']` |
| Bestilling av arrangementer | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP tilkobling | `$smtp_settings` |
| [SMTP](../admin-guide/email.md) | `$smtp_settings['secure']`, `$smtp_settings['allow_insecure_auth'] = false` |
| Legg ved iCalendar | `$mail_settings['icalendar']` |

## Rapporter og eksport

| Oppgave | Innstilling |
| --- | --- |
| Standard rapportområde | `$default_report_days` |
| CSV-separatorer og koding | `$csv_*` innstillinger |
| Offentlige rapportnøkler | `$report_keys_enabled`, `$report_keys` |
| Tillatelsesliste for offentlig område/rom | `$report_open_areas`, `$report_open_rooms` |
| `report.php` · GET | `$report_unauthenticated_get_enabled = false` |

## Områdestandarder

`web/areadefaults.inc.php` inneholder nye områdestandarder for:

- tids- eller periodemodus;
- oppløsning og åpningstider;
- forhånds- og varighetsgrenser;
- bruksgrenser;
- personvern;
- godkjenning, påminnelser og bekreftelse;
- registrering; og
- bestillingstyper.

Konfigurer eksisterende områder gjennom webgrensesnittet.

[Bestillingsregler](../admin-guide/booking-policies.md) · `$exempt_types`
