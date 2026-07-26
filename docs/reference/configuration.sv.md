# Konfigurationsreferens

Den här sidan mappar vanliga uppgifter till den relevanta inställningsgruppen i MRBS 1.12.2. De auktoritativa standardinställningarna och detaljerade kommentarerna finns kvar i `web/systemdefaults.inc.php` och `web/areadefaults.inc.php` från version 1.12.2.

## Kärninställningar

| Uppgift | Miljö |
| --- | --- |
| Ställ in installationens tidszon | `$timezone` |
| Välj MySQL eller PostgreSQL | `$dbsys` |
| Konfigurera databasåtkomst | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Ändra tabellprefix | `$db_tbl_prefix` |
| Ställ in grundläggande URL-beteende | `$url_base` och relaterade URL-inställningar |
| Aktivera multisite | `$multisite` |

## Kalender och display

| Uppgift | Miljö |
| --- | --- |
| Standardvy | `$default_view` |
| Veckans start | `$weekstarts` |
| Jobbar vardagar | `$weekdays` |
| Minikalendrar | `$display_mincals` |
| Tidslinje | `$show_timeline` |
| Datum- och tidsformat | `$datetime_formats` |
| Kioskläge | `$kiosk_mode_enabled` |

## Autentisering och åtkomst

| Uppgift | Miljö |
| --- | --- |
| Välj autentisering | `$auth["type"]` |
| Välj sessionsmetod | `$auth["session"]` |
| Neka utloggad åtkomst | `$auth['deny_public_access']` |
| Begränsa bokningen till administratörer | `$auth['only_admin_can_book']` |
| Kräv att administratörer följer policyn | `$auth['admin_must_obey_policies']` |
| Konfigurera LDAP | `$ldap_*` inställningar |
| Konfigurera SAML | `$auth['saml']` inställningar |

## E-post

| Uppgift | Miljö |
| --- | --- |
| Välj backend | `$mail_settings['admin_backend']` |
| Avsändare | `$mail_settings['from']` |
| Standardmottagare | `$mail_settings['recipients']` |
| Bokning av evenemang | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP anslutning | `$smtp_settings` |
| Bifoga iCalendar | `$mail_settings['icalendar']` |

## Rapporter och export

| Uppgift | Miljö |
| --- | --- |
| Standardrapportintervall | `$default_report_days` |
| CSV-separatorer och kodning | `$csv_*` inställningar |
| Offentliga rapportnycklar | `$report_keys_enabled`, `$report_keys` |
| Tillståndslista för offentliga utrymmen/rum | `$report_open_areas`, `$report_open_rooms` |

## Områdes standardinställningar

`web/areadefaults.inc.php` innehåller nya områdesstandarder för:

- tids- eller periodläge;
- upplösning och öppettider;
- förskotts- och varaktighetsgränser;
- användningsgränser;
- privatliv;
- godkännande, påminnelser och bekräftelse;
- registrering; och
- bokningstyper.

Konfigurera befintliga områden via webbgränssnittet.
