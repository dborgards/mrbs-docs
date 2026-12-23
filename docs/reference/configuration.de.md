# Konfigurationsreferenz

Diese Seite ordnet häufige Aufgaben den Einstellungsgruppen von MRBS 1.14.2 zu.
Maßgeblich bleiben Vorgaben und Kommentare in
`web/systemdefaults.inc.php` und `web/areadefaults.inc.php` der Version 1.14.2.

## Kerneinstellungen

| Aufgabe | Einstellung |
| --- | --- |
| Zeitzone der Installation | `$timezone` |
| MySQL oder PostgreSQL | `$dbsys` |
| Datenbankzugriff | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Tabellenpräfix | `$db_tbl_prefix` |
| Basis-URL-Verhalten | `$url_base` und verwandte URL-Einstellungen |
| Multisite aktivieren | `$multisite` |
| OPcache | `$debug_opcache_reset = false` (`$debug`) |

[Passwort zurücksetzen](../authentication/database.md)

Bei `db` setzt die Passwortwiederherstellung die vollständige öffentliche URL in
`$url_base` voraus, einschließlich Protokoll, Host und Installationspfad. Sonst
fehlt der Link im Anmeldeformular und der direkte Aufruf führt zurück zur
Anmeldung.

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
| ICU / `strftime` | `$force_strftime = false` |

`$clipped` entfernen. Für die Monatsansicht gilt weiterhin `$clipped_month`.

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
| `auth_basic` | `$auth['auth_basic']['passwd_file']` |
| `ext`, `nw` | `$auth['prog']`, `$auth['params']` |
| `db` | `$auth['db']['unique_email'] = false` |
| `db` · Passwort zurücksetzen | `$auth['db']['reset_key_expiry'] = 86400` |
| `php` | `$auth['session_php']['user_refresh_interval'] = 86400` |
| `php` | `$auth['session_php']['use_internal_php_handler'] = false` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['secret'] = ''` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['include_ip'] = true` |
| [GET / POST](../operations/security.md#credentials) | `$auth['log_credentials'] = false` |
| [`config`](../authentication/index.md) | `$auth['user'] = []` |
| [LDAP](../authentication/ldap.md) | `$ldap_host`, `$ldap_tls`, `$ldap_allow_insecure_auth = false` |
| [POP3](../authentication/external.md) | `$pop3_host`, `$pop3_port`, `$pop3_allow_insecure_auth = false` |
| [`check_language.php`](../admin-guide/text-and-translations.md) | `$auth['check_language_users'] = []`, `MRBS_CHECK_LANGUAGE_USERS` (Docker) |

Standardmäßig aktualisiert die erste Anfrage nach 24 Stunden das Benutzerprofil.
Das Intervall 0 deaktiviert die Prüfung. Beim internen PHP-Handler entfällt die
Verschlüsselung der Sitzungsdaten durch MRBS.

## E-Mail

| Aufgabe | Einstellung |
| --- | --- |
| Backend auswählen | `$mail_settings['admin_backend']` |
| Absender | `$mail_settings['from']` |
| Standardempfänger | `$mail_settings['recipients']` |
| Buchungsereignisse | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP-Verbindung | `$smtp_settings` |
| [SMTP](../admin-guide/email.md) | `$smtp_settings['secure']`, `$smtp_settings['allow_insecure_auth'] = false` |
| iCalendar anhängen | `$mail_settings['icalendar']` |

## Berichte und Export

| Aufgabe | Einstellung |
| --- | --- |
| Standardzeitraum | `$default_report_days` |
| CSV-Trennzeichen und Kodierung | `$csv_*` |
| Öffentliche Berichtsschlüssel | `$report_keys_enabled`, `$report_keys` |
| Erlaubte öffentliche Bereiche/Räume | `$report_open_areas`, `$report_open_rooms` |
| `report.php` · GET | `$report_unauthenticated_get_enabled = false` |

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

[Buchungsregeln](../admin-guide/booking-policies.md) · `$exempt_types`
