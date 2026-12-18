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

## 1.12.x → 1.13.3

[Versionshinweise zu MRBS 1.13.3](../reference/release-notes.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/UPGRADE.md)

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

Eine saubere Kopie der neuen Version installieren. Standortspezifische Dateien,
nicht alte Anwendungsdateien übernehmen.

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
