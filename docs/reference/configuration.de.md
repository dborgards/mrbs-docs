# Konfigurationsreferenz

Diese Seite ordnet häufige Aufgaben den Einstellungsgruppen von MRBS 1.12.2 zu.
Maßgeblich bleiben Vorgaben und Kommentare in
`web/systemdefaults.inc.php` und `web/areadefaults.inc.php` der Version 1.12.2.

## Kerneinstellungen

| Aufgabe | Einstellung |
| --- | --- |
| Zeitzone der Installation | `$timezone` |
| MySQL oder PostgreSQL | `$dbsys` |
| Datenbankzugriff | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Tabellenpräfix | `$db_tbl_prefix` |
| Basis-URL-Verhalten | `$url_base` und verwandte URL-Einstellungen |
| Multisite aktivieren | `$multisite` |

## Kalender und Anzeige

| Aufgabe | Einstellung |
| --- | --- |
| Standardansicht | `$default_view` |
| Wochenbeginn | `$weekstarts` |
| Arbeitstage | `$weekdays` |
| Minikalender | `$display_mincals` |
| Zeitlinie | `$show_timeline` |
| Datums- und Zeitformate | `$datetime_formats` |
| Kioskmodus | `$kiosk_mode_enabled` |

## Authentifizierung und Zugriff

| Aufgabe | Einstellung |
| --- | --- |
| Authentifizierung auswählen | `$auth["type"]` |
| Sitzungsmethode auswählen | `$auth["session"]` |
| Abgemeldeten Zugriff verweigern | `$auth['deny_public_access']` |
| Buchungen auf Admins beschränken | `$auth['only_admin_can_book']` |
| Regeln auch für Admins verlangen | `$auth['admin_must_obey_policies']` |
| LDAP konfigurieren | `$ldap_*` |
| SAML konfigurieren | `$auth['saml']` |

## E-Mail

| Aufgabe | Einstellung |
| --- | --- |
| Backend auswählen | `$mail_settings['admin_backend']` |
| Absender | `$mail_settings['from']` |
| Standardempfänger | `$mail_settings['recipients']` |
| Buchungsereignisse | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP-Verbindung | `$smtp_settings` |
| iCalendar anhängen | `$mail_settings['icalendar']` |

## Berichte und Export

| Aufgabe | Einstellung |
| --- | --- |
| Standardzeitraum | `$default_report_days` |
| CSV-Trennzeichen und Kodierung | `$csv_*` |
| Öffentliche Berichtsschlüssel | `$report_keys_enabled`, `$report_keys` |
| Erlaubte öffentliche Bereiche/Räume | `$report_open_areas`, `$report_open_rooms` |

## Bereichsvorgaben

`web/areadefaults.inc.php` enthält Vorgaben für neue Bereiche:

- Zeit- oder Periodenmodus;
- Raster und Öffnungszeiten;
- Vorlauf- und Dauergrenzen;
- Nutzungslimits;
- Datenschutz;
- Freigabe, Erinnerungen und Bestätigung;
- Registrierung; sowie
- Buchungstypen.

Vorhandene Bereiche werden über die Weboberfläche konfiguriert.
