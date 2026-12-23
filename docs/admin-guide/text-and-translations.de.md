# Texte und Übersetzungen

MRBS trennt die Begriffe der Oberfläche, standortspezifische Formulierungen,
Hilfeseiten und dieses MkDocs-Handbuch. Die richtige Ebene hält Änderungen
upgradesicher.

| Aufgabe | Richtiger Ort |
| --- | --- |
| Eine Bezeichnung für diese Installation ändern | `$vocab_override` in `config.inc.php` |
| Eine Oberflächensprache ergänzen oder pflegen | `web/lang/lang.<sprache>` |
| Die anwendungsinterne Hilfe übersetzen oder anpassen | `web/site_faq/site_faq_<sprache>.html` |
| Dieses Handbuch übersetzen | Datei mit Sprachsuffix unter `docs/` |

## Formulierungen eines Standorts überschreiben

Eine ausgelieferte Sprachdatei nicht verändern, nur um etwa „Raum“ umzubenennen.
Den Schlüssel in `web/lang/lang.en` suchen und überschreiben:

```php
$vocab_override['en']['mrbs'] = 'Resource Booking';
$vocab_override['de']['mrbs'] = 'Ressourcenbuchung';
$vocab_override['fr']['mrbs'] = 'Réservation de ressources';
$vocab_override['es']['mrbs'] = 'Reserva de recursos';
```

Die Reihenfolge lautet immer Sprache, dann Schlüssel:
`$vocab_override[LANG][TOKEN]`.

Weitere standortspezifische Schlüssel:

```php
$vocab_override['de']['room.coffee_machine'] = 'Kaffeemaschine';
$vocab_override['de']['entry.catering'] = 'Verpflegung';
$vocab_override['de']['entry.description.placeholder'] =
    'Informationen für das Raumteam ergänzen';
$vocab_override['de']['users.zip_code.oninvalid'] =
    'Bitte eine gültige Postleitzahl eingeben';
$vocab_override['de']['type.C'] = 'Kundenbuchung';
```

Eigene Felder behandelt [Eigene Felder](custom-fields.md). Buchungstypen
verwenden `type.X`, wobei `X` der konfigurierte Typcode ist.

Überschreibungen bleiben beim Upgrade erhalten, weil sie in der
Standortkonfiguration stehen. Ändert eine Version Bedeutung oder Kontext eines
Originalschlüssels, muss die Überschreibung dennoch geprüft werden.

## Platzhalter erhalten

Sprachtexte können `printf`-Platzhalter wie `%s`, `%d` oder positionale Formen
wie `%1$d` enthalten. Jeder Platzhalter und sein Typ müssen erhalten bleiben.
Argumente dürfen nur mit positionalen Platzhaltern umsortiert werden.

Auch beabsichtigte HTML-Fragmente, bedeutungstragende Zeichensetzung und
Leerzeichen erhalten. Texte mit null, einem und mehreren Elementen prüfen.

Für Pluralformen MessageFormatter verwenden. Jedes Muster braucht `other`. Ohne
`intl` stehen nur `one` für 1 und `other` zur Verfügung.

Meldungen zu Buchungsgrenzen, Teilnehmerzahlen und zum Zurücksetzen des Passworts
verwenden jetzt MessageFormatter. Alte `sprintf`-Muster in `$vocab_override`
funktionieren weiterhin, lösen bei benannten Werten aber eine Warnung wegen
veralteter Syntax aus.

```php
$vocab_override['en']['duration_hours'] =
    '{0, plural, one {# hour} other {# hours}}';
$vocab_override['en']['type_not_allowed'] =
    'You cannot book {room} for events of type {type}.';
```

### MessageFormatter · iCalendar {#calendar-messages}

Beim Kalenderimport verwenden Meldungen über neue Bereiche, Räume und die Anzahl
der Termine jetzt MessageFormatter. Die ICU-Syntax für Apostrophe funktioniert
auch ohne `intl`.

```php
$vocab_override['en']['creating_new_area'] = "Adding area ''{area}''";
$vocab_override['en']['creating_new_room'] = "Adding room ''{room}''";
$vocab_override['en']['events_imported'] =
    '{n, plural, one {# event imported} other {# events imported}}';
$vocab_override['en']['events_not_imported'] =
    '{n, plural, one {# event not imported} other {# events not imported}}';
```

[`LANGUAGE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/LANGUAGE.md) · [`message_formatter_categories.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/message_formatter_categories.php)

## Laufzeitsprache auswählen

Standardmäßig ermittelt MRBS die Sprache aus dem Browser:

```php
$disable_automatic_language_changing = false;
```

Eine feste Sprache wird so erzwungen:

```php
$disable_automatic_language_changing = true;
$default_language_tokens = 'de';
```

Der Wert muss zu einer vorhandenen Datei `web/lang/lang.*`.
Bei automatischer Sprachwahl hat die konfigurierte Gebietseinstellung Vorrang vor
den Browserpräferenzen. Eine fest vorgegebene Sprache geht beiden vor.

```php
$override_locale = 'de-DE';
$cli_language = 'de';
```

Das Betriebssystem des Servers muss `$override_locale` unterstützen.
`$cli_language` gilt für Aufrufe ohne Browser. Zur Diagnose schreibt
`$language_debug = true` Sprach- und Locale-Informationen ins Fehlerprotokoll;
danach wieder deaktivieren.

## Anwendungssprache anlegen oder pflegen

Englisch ist Referenz und Rückfall. Für den erkannten Sprachcode `xx`:

```console
cp web/lang/lang.en web/lang/lang.xx
```

Danach:

1. PHP-Einstiegszeile und alle `$vocab`-Schlüssel beibehalten.
2. Nur Textwerte, nicht die Schlüsselnamen übersetzen.
3. Die Datei als UTF-8 speichern.
4. Außer `&nbsp;` keine HTML-Entities verwenden, sondern UTF-8-Zeichen.
5. Platzhalter und beabsichtigtes Markup erhalten.
6. PHP-Syntax prüfen.

```console
php -l web/lang/lang.xx
```

Fehlt ein Text, prüft MRBS zuerst die konfigurierte Standardsprache und dann
Englisch. Eine lokale Überschreibung hat Vorrang.

`$vocab_override` → `lang.xx` → `$default_language_tokens` → `lang.en`

### Vollständigkeit prüfen

Alte Kopien von `checklang.php` aus dem Webverzeichnis entfernen.

`check_language.php` auf einer Testkopie ausführen. Nur Administratoren, die in
`$auth['check_language_users']` eingetragen sind, haben Zugriff.

```php
$auth['check_language_users'] = ['alice', 'bob'];
```

Docker · `MRBS_CHECK_LANGUAGE_USERS=alice,bob`

[`web/check_language.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/web/check_language.php) · `https://example.org/mrbs/check_language.php`

Sprache auswählen und die Dateiaktualisierung zunächst im Probelauf prüfen. Vor
dem Schreiben auf doppelte Schlüssel achten. Beim Speichern wird das Original als
`lang.xx.old` gesichert.

## Anwendungsinterne Hilfe übersetzen

Der Hilfetext stammt nicht aus `$vocab`, sondern aus eigenen Dateien:

```text
web/site_faq/site_faq.html
web/site_faq/site_faq_de.html
web/site_faq/site_faq_fr.html
web/site_faq/site_faq_es.html
```

Das Suffix wird ohne Unterstrich gewählt:

```php
$faqfilelang = 'de';
```

Alte Werte wie `'_de'` funktionieren aus Kompatibilitätsgründen noch, sind
aber veraltet. Die Einstellung ist von der Browsersprache unabhängig. Lokale
Änderungen ausgelieferter FAQ-Dateien müssen dokumentiert und beim Upgrade
erneut zusammengeführt werden.

## Dieses Handbuch übersetzen

Die Dokumentationswebsite verwendet Sprachsuffixe:

```text
docs/admin-guide/custom-fields.md
docs/admin-guide/custom-fields.de.md
docs/admin-guide/custom-fields.fr.md
docs/admin-guide/custom-fields.es.md
```

Englisch ist der Rückfall der Dokumentation. Diese Dateien ändern weder die
MRBS-Oberfläche noch deren Hilfeseite.

## Upgradesicherer Ablauf

1. Standortspezifische Texte in `$vocab_override` ablegen.
2. Lokal gepflegte Sprach- und FAQ-Dateien auflisten.
3. Neues und altes `lang.en` auf zusätzliche oder geänderte Schlüssel vergleichen.
4. `php -l` für jede geänderte Sprachdatei ausführen.
5. `check_language.php` in einer geschützten Entwicklungsinstanz ausführen.
6. FAQ-Änderungen getrennt prüfen.
7. Alle aktiven Sprachen vor der Bereitstellung testen.

## Prüfliste

- Browsererkennung und feste Vorgabe wählen die erwartete Sprache.
- Fehlende Schlüssel fallen auf verständliches Englisch zurück.
- Navigation, Formulare, Fehler, Freigaben und Administration werden korrekt dargestellt.
- `%s`, `%d` und positionale Platzhalter erhalten die richtigen Werte.
- Datum, Uhrzeit, Wochentage und Zeitzonen verwenden die beabsichtigte Locale.
- E-Mails, Berichte, Exporte und Kommandozeilenaufgaben verwenden die richtige Sprache.
- Eigene Felder, Buchungstypen, Platzhalter und Validierungsmeldungen sind übersetzt.
- Die Hilfe verwendet die erwartete `site_faq`-Datei.
- Protokolle enthalten kein dauerhaftes Sprachdebugging und keine sensiblen Formularwerte.
