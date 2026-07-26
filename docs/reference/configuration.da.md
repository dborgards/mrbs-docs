# Konfigurationsreference

Denne side kortlægger almindelige opgaver til den relevante indstillingsgruppe i MRBS 1.12.2. De autoritative standardindstillinger og detaljerede kommentarer forbliver i `web/systemdefaults.inc.php` og `web/areadefaults.inc.php` fra 1.12.2-udgivelsen.

## Kerneindstillinger

| Opgave | Indstilling |
| --- | --- |
| Indstil installationens tidszone | `$timezone` |
| Vælg MySQL eller PostgreSQL | `$dbsys` |
| Konfigurer databaseadgang | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Skift tabelpræfiks | `$db_tbl_prefix` |
| Indstil grundlæggende URL-adfærd | `$url_base` og relaterede URL-indstillinger |
| Aktiver multisite | `$multisite` |

## Kalender og display

| Opgave | Indstilling |
| --- | --- |
| Standardvisning | `$default_view` |
| Ugestart | `$weekstarts` |
| Arbejder hverdage | `$weekdays` |
| Mini kalendere | `$display_mincals` |
| Tidslinje | `$show_timeline` |
| Dato- og tidsformater | `$datetime_formats` |
| Kiosktilstand | `$kiosk_mode_enabled` |

## Autentificering og adgang

| Opgave | Indstilling |
| --- | --- |
| Vælg godkendelse | `$auth["type"]` |
| Vælg sessionsmetode | `$auth["session"]` |
| Afvis logget ud adgang | `$auth['deny_public_access']` |
| Begræns reservation til administratorer | `$auth['only_admin_can_book']` |
| Kræv, at administratorer adlyder politik | `$auth['admin_must_obey_policies']` |
| Konfigurer LDAP | `$ldap_*` indstillinger |
| Konfigurer SAML | `$auth['saml']` indstillinger |

## E-mail

| Opgave | Indstilling |
| --- | --- |
| Vælg backend | `$mail_settings['admin_backend']` |
| Afsender | `$mail_settings['from']` |
| Standardmodtagere | `$mail_settings['recipients']` |
| Booking af arrangementer | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP forbindelse | `$smtp_settings` |
| Vedhæft iCalendar | `$mail_settings['icalendar']` |

## Rapporter og eksport

| Opgave | Indstilling |
| --- | --- |
| Standard rapportinterval | `$default_report_days` |
| CSV-separatorer og kodning | `$csv_*` indstillinger |
| Offentlige rapportnøgler | `$report_keys_enabled`, `$report_keys` |
| Tilladelsesliste for offentligt område/rum | `$report_open_areas`, `$report_open_rooms` |

## Områdestandarder

`web/areadefaults.inc.php` indeholder nye områdestandarder for:

- tids- eller periodetilstand;
- opløsning og åbningstider;
- forskuds- og varighedsgrænser;
- brugsgrænser;
- privatliv;
- godkendelse, påmindelser og bekræftelse;
- registrering; og
- booking typer.

Konfigurer eksisterende områder via webgrænsefladen.
