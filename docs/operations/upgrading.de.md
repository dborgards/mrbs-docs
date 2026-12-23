# Aktualisierung

Ein MRBS-Upgrade ist als Anwendungs- und Datenbankänderung zu planen.

## Vor dem Upgrade

1. Versionshinweise aller übersprungenen Versionen lesen.
2. Datenbank sichern und Wiederherstellung prüfen.
3. `config.inc.php`, eigene Themes, FAQ-Dateien und lokale Änderungen sichern.
4. PHP-, Datenbank-, Authentifizierungs- und Mailkonfiguration erfassen.
5. Für Produktionssysteme ein Wartungsfenster planen.

!!! warning

    Installation nicht einfach überschreiben und auf den Erhalt lokaler
    Änderungen vertrauen. Konfiguration mit dem neuen Beispiel vergleichen und
    beabsichtigte Überschreibungen neu anwenden.

## 1.14.1 → 1.14.2 {#cookie-upgrade}

[Versionshinweise zu MRBS 1.14.2](../reference/release-notes.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

[Cookie-Sitzungen](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

- Wenn `$auth['session_cookie']['secret']` fehlt, leer ist oder noch den alten
  Standardwert hat, erzeugt MRBS beim ersten Zugriff einen zufälligen
  Signaturschlüssel und speichert ihn in der Datenbank. Nach dem
  Schlüsselwechsel müssen sich die Benutzer erneut anmelden.
- MRBS berücksichtigt jetzt `$auth['session_cookie']['include_ip']`. Bei der
  Voreinstellung `true` erfordert ein Wechsel der IP-Adresse eine erneute
  Anmeldung. Nur dann auf `false` setzen, wenn häufige Adresswechsel die Nutzung
  beeinträchtigen.

## 1.14.0 → 1.14.1 {#calendar-url}

**Kalenderimport per URL**

Die endgültige HTTP- oder HTTPS-URL verwenden. Der Hostname darf nur auf
öffentliche IP-Adressen verweisen. Der Webserver muss den Host direkt erreichen
können. MRBS folgt keinen Weiterleitungen.

Kalender aus dem Intranet oder von einer privaten Adresse herunterladen und als
Datei importieren.

## 1.13.x → 1.14.0

- Alte Kopien von `checklang.php` aus dem Webverzeichnis entfernen.
  [`check_language.php`](../admin-guide/text-and-translations.md) auf einer
  Testkopie ausführen. Nur Administratoren, die in `$auth['check_language_users']`
  eingetragen sind, haben Zugriff.
- Bei [`config`](../authentication/index.md) entfallen die Beispielkonten. Eigene
  Benutzer in `config.inc.php` unter `$auth['user']` eintragen.
- Für die [LDAP](../authentication/ldap.md)-Anmeldung mit Passwort ist
  standardmäßig LDAPS oder StartTLS erforderlich. Schlägt StartTLS fehl, bricht
  der Verbindungsaufbau immer ab.
- [POP3](../authentication/external.md#pop3) mit USER/PASS erfordert standardmäßig
  eine verschlüsselte Verbindung.
- [SMTP](../admin-guide/email.md) mit Anmeldung erfordert standardmäßig TLS. Bei
  leerem `$smtp_settings['secure']` wird STARTTLS verwendet.

!!! warning

    Diese Ausnahmen deaktiviert lassen. Andernfalls können Passwörter im Netz im
    Klartext übertragen werden.

    ```php
    $ldap_allow_insecure_auth = false;
    $pop3_allow_insecure_auth = false;
    $smtp_settings['allow_insecure_auth'] = false;
    ```

## 1.12.x → 1.13.x

Bei `db` setzt die Passwortwiederherstellung die vollständige öffentliche URL in
`$url_base` voraus, einschließlich Protokoll, Host und Installationspfad. Sonst
fehlt der Link im Anmeldeformular und der direkte Aufruf führt zurück zur
Anmeldung.

```php
$url_base = "https://example.org/mrbs";
```

- Bei `ext` und `nw` Argumente mit Leerzeichen als Array übergeben. Die Anwendung
  trennt Zeichenketten an Leerraum und wertet Shell-Anführungszeichen nicht aus.
- Beim CSV-Export erhalten Textwerte mit `=`, `+`, `-`, `@`, `TAB`, `CR` am Anfang
  einen vorangestellten Apostroph. Zahlen bleiben unverändert. Nachgelagerte Importe
  prüfen.
- `$clipped` entfernen. Für die Monatsansicht gilt weiterhin `$clipped_month`.

[Externes Programm](../authentication/external.md) · [Suche und Berichte](../user-guide/search-and-reports.md)

## Anwendungsdateien ersetzen

Den Inhalt von `web/` in einem neuen Verzeichnis installieren. Beim
Überschreiben des alten Verzeichnisses können veraltete Dateien zurückbleiben.

Insbesondere:

- mit der neuen `config.inc.php-sample` beginnen;
- notwendige Werte aus der alten `config.inc.php` übertragen;
- eigene Themes und FAQ-Inhalte bewusst wieder anwenden; und
- neue Vorgabedateien nicht durch alte Kopien ersetzen.

## Datenbank aktualisieren

Das Standardschema bleibt bei Version 82. Die Installationsskripte keinesfalls
erneut in eine bestehende Datenbank einspielen.

MRBS aktualisiert unterstützte historische Schemata beim ersten
Anwendungsstart automatisch. Dabei kann es Zugangsdaten mit Rechten zur
Tabellenänderung anfordern.

Ein separates Upgrade-Konto verwenden, wenn das Laufzeitkonto das Schema nicht
ändern darf.

## Prüfung

In einer Testmail zur Passwortwiederherstellung Host und Pfad prüfen. Dann in zwei
Sitzungen gleichzeitig denselben Raum für dieselbe Zeit buchen. Nur eine Buchung
darf erfolgreich sein.

Bei einem Raumwechsel den bisherigen und den neuen Raum prüfen. Bei einer zu
langen Buchung von einem ausgenommenen zu einem eingeschränkten Typ wechseln. Die
Warnung zur Höchstdauer muss wieder erscheinen.

Nach dem Upgrade testen:

- An- und Abmeldung;
- Administratorzugriff;
- Tages-, Wochen- und Monatsansicht;
- Erstellen, Bearbeiten und Löschen;
- Buchungsserien;
- Freigabe und Registrierung;
- Suche, Berichte und Export;
- E-Mail-Zustellung; sowie
- Integrationen wie LDAP, SAML oder CMS-Anmeldung.

Auf der Administratorseite **Hilfe** erwartete MRBS- und Schemaversion prüfen.

## Rückkehr

Eine Rückkehr benötigt vorherige Anwendungsdateien und eine kompatible
Datenbanksicherung. Nur Dateien zurückzusetzen kann die alte Anwendung mit
einem neueren Schema verbinden.
