# Konfigurasjonsreferanse

Denne siden kartlegger vanlige oppgaver til den relevante innstillingsgruppen i MRBS 1.12.2. De autoritative standardinnstillingene og de detaljerte kommentarene forblir i `web/systemdefaults.inc.php` og `web/areadefaults.inc.php` fra 1.12.2-utgivelsen.

## Kjerneinnstillinger

| Oppgave | Innstilling |
| --- | --- |
| Still inn installasjonstidssonen | `$timezone` |
| Velg MySQL eller PostgreSQL | `$dbsys` |
| Konfigurer databasetilgang | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Endre tabellprefiks | `$db_tbl_prefix` |
| Angi grunnleggende URL-atferd | `$url_base` og relaterte URL-innstillinger |
| Aktiver multisite | `$multisite` |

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

## E-post

| Oppgave | Innstilling |
| --- | --- |
| Velg sendemetode | `$mail_settings['admin_backend']` |
| Avsender | `$mail_settings['from']` |
| Standard mottakere | `$mail_settings['recipients']` |
| Bestilling av arrangementer | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP tilkobling | `$smtp_settings` |
| Legg ved iCalendar | `$mail_settings['icalendar']` |

## Rapporter og eksport

| Oppgave | Innstilling |
| --- | --- |
| Standard rapportområde | `$default_report_days` |
| CSV-separatorer og koding | `$csv_*` innstillinger |
| Offentlige rapportnøkler | `$report_keys_enabled`, `$report_keys` |
| Tillatelsesliste for offentlig område/rom | `$report_open_areas`, `$report_open_rooms` |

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
