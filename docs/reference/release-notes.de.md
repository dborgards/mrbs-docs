# Versionshinweise zu MRBS 1.14.2

[Aktualisierung](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

## [1.14.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.2) · 2026-12-23

- [Cookie-Sitzungen](../operations/upgrading.md#cookie-upgrade) · MRBS ignoriert
  den alten, öffentlich bekannten Signaturschlüssel und bindet Cookie-Sitzungen
  standardmäßig an die IP-Adresse des Clients.
- Jede Cookie-Sitzung behält ihre eigene Ablaufzeit. Beim Speichern einer
  Sitzung entstehen keine zusätzlichen Zeilen mehr in `variables`.
- [Multisite](../operations/multisite.md) · Für `site` einen einzelnen
  Verzeichnisnamen angeben. Bei `.`, `..` oder Namen mit `/`, `\` oder einem
  Nullbyte antwortet MRBS mit HTTP 403.
- [`$auth['log_credentials']`](../operations/security.md#credentials) · Im
  Fehlerprotokoll maskiert MRBS standardmäßig Benutzernamen und Passwörter aus
  GET- und POST-Anfragen. Das gilt auch für Schlüssel zum Zurücksetzen von
  Passwörtern und zum Abrufen von Berichten.

## [1.14.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.1) · 2026-12-23

- [Kalenderimport per URL](../operations/upgrading.md#calendar-url) · Die
  endgültige HTTP- oder HTTPS-URL verwenden. Der Hostname darf nur auf
  öffentliche IP-Adressen verweisen. Der Webserver muss den Host direkt
  erreichen können. MRBS folgt keinen Weiterleitungen.
- MRBS verhindert, dass manipulierte Anmeldelinks auf fremde Websites
  weiterleiten.
- Wer Benutzerkonten verwaltet, kann nur Konten bis zur eigenen Zugriffsstufe
  bearbeiten.
- MRBS prüft die Berechtigung zum Bearbeiten der ursprünglichen Buchung, bevor
  es Details per E-Mail verschickt. Wird die Änderung zurückgerollt, verwirft
  MRBS die vorgemerkten Benachrichtigungen.
- [`$vocab_override`](../admin-guide/text-and-translations.md#calendar-messages)
  · Beim Kalenderimport verwenden Meldungen über neue Bereiche, Räume und die
  Anzahl der Termine jetzt MessageFormatter. Die ICU-Syntax für Apostrophe
  funktioniert auch ohne `intl`.

## [1.14.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.0) · 2026-12-20

- Die Version behebt XSS-Schwachstellen in den Meldungen beim Kalenderimport und
  in der Druckansicht von DataTables.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)
- Bei [`config`](../authentication/index.md) entfallen die Beispielkonten. Eigene
  Benutzer in `config.inc.php` unter `$auth['user']` eintragen.
  [GHSA-jvcm-rprf-v8w7](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-jvcm-rprf-v8w7)
- Für die [LDAP](../authentication/ldap.md)-Anmeldung mit Passwort ist
  standardmäßig LDAPS oder StartTLS erforderlich. Schlägt StartTLS fehl, bricht
  der Verbindungsaufbau immer ab.
  [GHSA-hrcp-5jwx-32hx](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-hrcp-5jwx-32hx) · [GHSA-xggv-4m88-cf5m](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-xggv-4m88-cf5m)
- [POP3](../authentication/external.md#pop3) mit USER/PASS erfordert standardmäßig
  eine verschlüsselte Verbindung.
  [GHSA-956r-34r9-jw6q](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-956r-34r9-jw6q) · [GHSA-42hc-9jg8-4w97](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42hc-9jg8-4w97)
- [SMTP](../admin-guide/email.md) mit Anmeldung erfordert standardmäßig TLS. Bei
  leerem `$smtp_settings['secure']` wird STARTTLS verwendet.
  [GHSA-4f28-36q2-hxv8](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-4f28-36q2-hxv8)
- Alte Kopien von `checklang.php` aus dem Webverzeichnis entfernen.
  [`check_language.php`](../admin-guide/text-and-translations.md) auf einer
  Testkopie ausführen. Nur Administratoren, die in `$auth['check_language_users']`
  eingetragen sind, haben Zugriff.
  [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)
- Docker · `MRBS_CHECK_LANGUAGE_USERS` → `$auth['check_language_users']`
- Meldungen zu Buchungsgrenzen, Teilnehmerzahlen und zum Zurücksetzen des
  Passworts verwenden jetzt MessageFormatter. Alte `sprintf`-Muster in
  `$vocab_override` funktionieren weiterhin, lösen bei benannten Werten aber eine
  Warnung wegen veralteter Syntax aus.
- `$db_login` und `$db_password` in einer Datei außerhalb des Webroots speichern.
  Die Datei in [`config.inc.php`](../admin-guide/config-file.md) über einen
  absoluten Pfad einbinden.
- Guzzle 7.19.1 · Promises 2.6.2 · PSR-7 2.13.8

## [1.13.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.3) · 2026-12-12

- Beim Kalenderimport maskiert MRBS Dateinamen vor der Anzeige und verhindert so
  Cross-Site-Scripting (XSS).
  [GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp)
- Eine Datenbanktransaktion verhindert jetzt, dass gleichzeitige Anfragen denselben
  Raum für dieselbe Zeit doppelt buchen.
- Beim Wechsel des Buchungstyps prüft das Formular die Höchstdauer erneut und
  berücksichtigt die Ausnahmen für den neuen Typ.
- Unter PostgreSQL lassen sich Räume wieder umbenennen. Fehlermeldungen beim
  Bearbeiten eines Bereichs zeigen Sonderzeichen korrekt an.
  [#4097](https://github.com/meeting-room-booking-system/mrbs-code/issues/4097)
- PHPMailer 7.5.0 · DataTables 3.1.6 · Buttons 4.1.4
- Meldungen zur Höchstdauer verwenden sprachabhängige Pluralformen. Die
  Sprachdateien der Tabellen folgen BCP 47. Installationsanleitung,
  Authentifizierungsdokumentation und Versionsverlauf liegen jetzt als Markdown vor.

## [1.13.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.2) · 2026-11-28

- NetWare (`nw`) · Das externe Programm erhält den Benutzernamen als einzelnes
  Argument.
  [GHSA-r36v-wm3p-29q6](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r36v-wm3p-29q6)
- POP3 · Nach dem erneuten Verbindungsaufbau prüft der Client die Serverbegrüßung
  und weist Zeilenumbrüche in Zugangsdaten zurück.
  [GHSA-r4hh-fv49-vh6c](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r4hh-fv49-vh6c)
- Bei `ext` und `nw` Argumente mit Leerzeichen als Array übergeben. Die Anwendung
  trennt Zeichenketten an Leerraum und wertet Shell-Anführungszeichen nicht aus.
- `$clipped` entfernen. Für die Monatsansicht gilt weiterhin `$clipped_month`.
- Eine Erinnerung für einen einzelnen Termin aktualisiert die Erinnerungszeit der
  zugehörigen Serie und aller ihrer Termine. Nach einem Konflikt öffnet sich das
  Formular auch dann wieder, wenn ein konfiguriertes Pflichtfeld in der Datenbank
  fehlt.

## [1.13.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.1) · 2026-11-21

- MessageFormatter steuert die Pluralformen bei Dauerangaben und ausstehenden
  Buchungen.
  [Platzhalter erhalten](../admin-guide/text-and-translations.md)
- [`$auth['session_php']['use_internal_php_handler']`](../admin-guide/config-file.md)
  aktiviert bei Bedarf den internen Sitzungsspeicher. Standard bleibt der
  Datenbank-Handler, sofern die Datenbank ihn unterstützt.
- Suche, Seitenauswahl und Sammellöschung in Berichten funktionieren wieder. Der
  QR-Code im Kioskmodus verwendet den richtigen Pfad. Beim Kopieren der
  E-Mail-Adressen aus der Benutzerliste entfallen Duplikate.

## [1.13.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.0) · 2026-11-12

- Bei `db` setzt die Passwortwiederherstellung die vollständige öffentliche URL in
  `$url_base` voraus, einschließlich Protokoll, Host und Installationspfad. Sonst
  fehlt der Link im Anmeldeformular und der direkte Aufruf führt zurück zur
  Anmeldung.
  [GHSA-73cv-hx7f-9v27](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-73cv-hx7f-9v27)
- Beim CSV-Export erhalten Textwerte mit `=`, `+`, `-`, `@`, `TAB`, `CR` am Anfang
  einen vorangestellten Apostroph. Zahlen bleiben unverändert. Nachgelagerte Importe
  prüfen.
  [GHSA-9rvp-v4ff-wpwr](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-9rvp-v4ff-wpwr)
- Nur Buchungsadministratoren dürfen weitere Informationen anfordern. Normale
  Benutzer können Administratoren nur an eigene Buchungen erinnern.
  [GHSA-rgxh-mqpj-353h](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rgxh-mqpj-353h)
- LDAP · Die Anwendung maskiert Filterwerte und Bestandteile des Distinguished Name
  getrennt mit `ldap_escape()`.
  [GHSA-r543-f38c-cq6v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r543-f38c-cq6v)

## [1.12.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.12.3) · 2026-11-07

- `ext` übergibt Argumente einzeln. Unter Windows die Mindestversion des verwendeten
  Versionszweigs prüfen.
  [GHSA-m25x-gcj8-36f9](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-m25x-gcj8-36f9)
- XSS · Unbekannte Sprachschlüssel werden vor der Ausgabe maskiert.
  [GHSA-5wqw-q7gh-j65v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-5wqw-q7gh-j65v)
- [`$auth['db']['unique_email']`](../authentication/database.md) kann eindeutige
  E-Mail-Adressen erzwingen.
- [`$auth['session_php']['user_refresh_interval']`](../admin-guide/config-file.md)
  steuert den Profilabgleich. Ändert sich die Zugriffsstufe, wird die Sitzungs-ID
  erneuert.