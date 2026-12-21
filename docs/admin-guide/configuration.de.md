# Konfiguration

MRBS lädt Anwendungsvorgaben und wendet anschließend lokale Überschreibungen
an.

## Konfigurationsdateien

| Datei | Zweck | Direkt bearbeiten? |
| --- | --- | --- |
| `config.inc.php` | Lokale Einstellungen und Geheimnisse | Ja |
| `config.inc.php-sample` | Vorlage | Kopieren |
| `systemdefaults.inc.php` | Dokumentierte Systemvorgaben | Nein |
| `areadefaults.inc.php` | Vorgaben für neue Bereiche | Nein |

Eine gewünschte Zuweisung aus einer Vorgabedatei nach `config.inc.php`
kopieren:

```php
// Aus systemdefaults.inc.php kopiert und für diese Installation überschrieben.
$default_view = "week";
```

!!! danger

    `config.inc.php` enthält Datenbank-, Mail- oder
    Identitätsanbieter-Zugangsdaten. Sie darf nicht in ein öffentliches
    Repository gelangen.

## Minimale Konfiguration

Eine neue Installation benötigt üblicherweise:

```php
$timezone = "Europe/Berlin";
$url_base = "https://example.org/mrbs";
$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = "mrbs_";
```

`$db_login` und `$db_password` in einer Datei außerhalb des Webroots speichern.
Die Datei in [`config.inc.php`](../getting-started/installation.md) über einen
absoluten Pfad einbinden.

[Passwort zurücksetzen](../authentication/database.md) · `db` / `$url_base`

## System- und Bereichsvorgaben

`areadefaults.inc.php` initialisiert neue Bereiche. Bestehende Bereiche werden
über **Räume** verwaltet; eine Änderung der Vorgabe überschreibt ihre
Datenbankwerte nicht.

## Lokale Überschreibungen ordnen

Zusammengehörige Werte gruppieren:

```php
/******************
 * Authentifizierung
 ******************/
$auth["type"] = "db";
$auth["session"] = "php";

/********
 * E-Mail
 ********/
$mail_settings['admin_backend'] = 'smtp';
$smtp_settings['host'] = 'mail.example.org';
```

Nicht offensichtliche Entscheidungen kurz begründen. Nicht die gesamte
Vorgabedatei kopieren, da dies die Prüfung späterer Upgrades erschwert.

## Änderungen sicher anwenden

1. `config.inc.php` sichern.
2. Eine zusammengehörige Einstellungsgruppe ändern.
3. Syntax prüfen:

   ```console
   php -l config.inc.php
   ```

4. Als Administrator, normaler Benutzer und abgemeldeter Besucher testen.
5. Zugangsdaten aus Logs, Screenshots und Fehlermeldungen entfernen.

Eine vollständige Anleitung enthält das Kapitel
[`config.inc.php` im Detail](config-file.md). Die
[Konfigurationsreferenz](../reference/configuration.md) ordnet Aufgaben den
Einstellungen zu.
