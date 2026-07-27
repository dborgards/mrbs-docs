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
| Aktivér flere websteder | `$multisite` |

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

## E-mail

| Opgave | Indstilling |
| --- | --- |
| Vælg afsendelsesmetode | `$mail_settings['admin_backend']` |
| Afsender | `$mail_settings['from']` |
| Standardmodtagere | `$mail_settings['recipients']` |
| Bookinghændelser | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP-forbindelse | `$smtp_settings` |
| Vedhæft iCalendar | `$mail_settings['icalendar']` |

## Rapporter og eksport

| Opgave | Indstilling |
| --- | --- |
| Standardinterval for rapporter | `$default_report_days` |
| CSV-separatorer og kodning | `$csv_*` indstillinger |
| Offentlige rapportnøgler | `$report_keys_enabled`, `$report_keys` |
| Tilladelsesliste for offentlige områder/lokaler | `$report_open_areas`, `$report_open_rooms` |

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
