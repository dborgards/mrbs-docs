# Versionshinweise zu MRBS 1.13.3

[Aktualisierung](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/UPGRADE.md)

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