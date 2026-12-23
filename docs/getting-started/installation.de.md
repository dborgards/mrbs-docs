# Installation

Eine MRBS-Installation besteht aus Anwendungsdateien, Datenbanktabellen und der
lokalen Konfiguration.

## 1. Anwendungsdateien installieren

Das Release MRBS 1.14.2 außerhalb des Webroots entpacken und nur den Inhalt des
Verzeichnisses `web/` veröffentlichen:

```console
curl -fL https://github.com/meeting-room-booking-system/mrbs-code/archive/refs/tags/v1.14.2.tar.gz -o mrbs-1.14.2.tar.gz
tar -xzf mrbs-1.14.2.tar.gz
cd mrbs-code-1.14.2
cp -R web /var/www/mrbs
```

!!! warning

    Datenbankskripte, Tests und Projektdateien außerhalb von `web/` müssen
    nicht öffentlich erreichbar sein.

## 2. Datenbank anlegen

=== "MySQL oder MariaDB"

    ```console
    mysqladmin create mrbs
    mysql mrbs < tables.my.sql
    ```

=== "PostgreSQL"

    ```console
    createdb -E UTF8 -T template0 mrbs
    psql -a -f tables.pg.sql mrbs
    ```

    Falls das Laufzeitkonto ausdrückliche Berechtigungen benötigt, ist
    `grant.pg.sql` zu prüfen.

Die Schemadateien verwenden standardmäßig das Präfix `mrbs_`. Wird
`$db_tbl_prefix` geändert, muss dasselbe Präfix auch durchgängig im Schema
verwendet werden.

## 3. Konfiguration erstellen

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Mindestens Zeitzone und Datenbankzugang konfigurieren:

```php
$timezone = "Europe/Berlin";
$url_base = "https://raeume.example.org";
$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = "mrbs_";
```

`$db_login` und `$db_password` in einer Datei außerhalb des Webroots speichern.
Die Datei in `config.inc.php` über einen absoluten Pfad einbinden.

`/etc/mrbs/database-secrets.php`

```php
<?php
$db_login = "mrbs";
$db_password = "dieses-passwort-ersetzen";
```

Für PostgreSQL verwenden:

```php
$dbsys = "pgsql";
```

Leserechte für beide Dateien nur dem Webserverkonto und vertrauenswürdigen
Administratoren erteilen.

Bei `db` setzt die Passwortwiederherstellung die vollständige öffentliche URL in
`$url_base` voraus, einschließlich Protokoll, Host und Installationspfad. Sonst
fehlt der Link im Anmeldeformular und der direkte Aufruf führt zurück zur
Anmeldung.

## 4. MRBS öffnen

Die konfigurierte URL im Browser öffnen, zum Beispiel:

```text
https://raeume.example.org/
```

Bei der voreingestellten
`db`-Authentifizierung fordert MRBS zur Erstellung des ersten Administrators
auf. Weiter mit der [Ersteinrichtung](first-setup.md).

## Zuständigkeit der Konfigurationsdateien

`systemdefaults.inc.php` und `areadefaults.inc.php` nicht bearbeiten.
Gewünschte Zuweisungen nach `config.inc.php` kopieren und dort überschreiben.

- `systemdefaults.inc.php` enthält Anwendungsvorgaben;
- `areadefaults.inc.php` Vorgaben für neu angelegte Bereiche;
- `config.inc.php` standortspezifische Überschreibungen.
