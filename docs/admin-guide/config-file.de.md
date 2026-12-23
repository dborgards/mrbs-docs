# `config.inc.php` im Detail

`web/config.inc.php` ist die installationsspezifische Konfigurationsdatei von
MRBS. Sie enthält lokale Regeln und meist auch Geheimnisse. Sie gehört zur
Betriebsumgebung, nicht zum Anwendungscode.

## Datei erstellen

MRBS liefert nur die Vorlage `web/config.inc.php-sample` aus:

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Immer mit der Vorlage derselben MRBS-Version beginnen.

## Ladereihenfolge

Der gemeinsame Bootstrap lädt:

1. `systemdefaults.inc.php`
2. `areadefaults.inc.php`
3. `config.inc.php`
4. `site_config.inc`
5. interne Prüfung und Kompatibilitätslogik

Spätere Zuweisungen überschreiben frühere Werte.

```mermaid
flowchart LR
  System[Systemvorgaben] --> Area[Vorgaben für neue Bereiche]
  Area --> Local[config.inc.php]
  Local --> Site[Site-Konfiguration]
  Site --> Check[Prüfung und Kompatibilität]
```

!!! important

    Werte bestehender Bereiche liegen in der Datenbank und werden über
    **Räume** bearbeitet. Geänderte Bereichsvorgaben schreiben diese Werte
    nicht um.

## PHP-Syntax

Die Konfiguration ist ausführbares PHP:

```php
$timezone = 'Europe/Berlin';
$default_view = "week";
$kiosk_mode_enabled = false;
$search["count"] = 30;
```

Echte Boolesche Werte statt Zeichenketten verwenden:

```php
$mail_settings['disabled'] = false;   // Richtig
$mail_settings['disabled'] = "false"; // Falsch: nichtleere Zeichenkette
```

Für Arrays können beide von PHP unterstützten Schreibweisen verwendet werden:

```php
$auth['admin'] = array('alice', 'bob');
$report_open_areas = [1, 3];
```

Kein schließendes `?>` einfügen. Unbeabsichtigte Ausgabe kann Header und
Cookies beschädigen.

## Mindestkonfiguration

```php
$timezone = 'Europe/Berlin';

$url_base = "https://example.org/mrbs";
$dbsys = 'mysql';
$db_host = 'localhost';
$db_database = 'mrbs';
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = 'mrbs_';
$db_persist = false;
```

`$db_login` und `$db_password` in einer Datei außerhalb des Webroots speichern.
Die Datei in [`config.inc.php`](../getting-started/installation.md) über einen
absoluten Pfad einbinden.

Die Zeitzone der Räume verwenden – sie kann von der Serverzeitzone abweichen.

## Datenbank

### Datenbank auswählen

```php
$dbsys = 'mysql'; // MySQL oder MariaDB
```

oder:

```php
$dbsys = 'pgsql'; // PostgreSQL
```

### Verbindungsverhalten

Bei MySQL kann `localhost` einen Unix-Socket auswählen. `127.0.0.1` erzwingt
TCP. Nichtstandardports werden separat gesetzt:

```php
$db_host = '127.0.0.1';
$db_port = 3306;
```

PostgreSQL-Installationen mit mehreren Schemas können Folgendes setzen:

```php
$db_schema = 'public';
```

Das Tabellenpräfix muss zum installierten Schema passen:

```php
$db_tbl_prefix = 'mrbs_';
```

Persistente
Verbindungen nur nach Messung und Prüfung von Transaktionen und Sperren
aktivieren.

## URL und Reverse Proxy

Bei `db` setzt die Passwortwiederherstellung die vollständige öffentliche URL in
`$url_base` voraus, einschließlich Protokoll, Host und Installationspfad. Sonst
fehlt der Link im Anmeldeformular und der direkte Aufruf führt zurück zur
Anmeldung.

MRBS ermittelt seine URL normalerweise aus der Anfrage. Hinter Reverse Proxy,
Pfadpräfix oder besonderem Virtual Host können die passenden URL-Einstellungen
aus `systemdefaults.inc.php` nach `config.inc.php` kopiert werden.

Die externe URL muss Schema und Host der Benutzer enthalten. Danach Anmeldung,
E-Mail-Links, iCalendar, Kiosk, Multisite und HTTPS-Weiterleitungen testen.

[Passwort zurücksetzen](../authentication/database.md)

## Authentifizierung und Sitzung

```php
$auth["type"] = "db";
$auth["session"] = "php";
```

Für LDAP beispielsweise:

```php
$auth["type"] = "ldap";
$auth["session"] = "php";
```

Beispielbenutzer und -passwörter nicht übernehmen. Administratoren explizit
zuordnen und normale Benutzer separat testen. Siehe
[Authentifizierung](../authentication/index.md).

```php
$auth['session_php']['user_refresh_interval'] = 24 * 3600;
$auth['session_php']['use_internal_php_handler'] = false;
```

Standardmäßig aktualisiert die erste Anfrage nach 24 Stunden das Benutzerprofil.
Das Intervall 0 deaktiviert die Prüfung. Beim internen PHP-Handler entfällt die
Verschlüsselung der Sitzungsdaten durch MRBS.

### Cookie-Sitzungen {#session-cookie}

`$auth['session'] = 'cookie'`

Wenn `$auth['session_cookie']['secret']` fehlt, leer ist oder noch den alten
Standardwert hat, erzeugt MRBS beim ersten Zugriff einen zufälligen
Signaturschlüssel und speichert ihn in der Datenbank. Nach dem Schlüsselwechsel
müssen sich die Benutzer erneut anmelden.

MRBS berücksichtigt jetzt `$auth['session_cookie']['include_ip']`. Bei der
Voreinstellung `true` erfordert ein Wechsel der IP-Adresse eine erneute
Anmeldung. Nur dann auf `false` setzen, wenn häufige Adresswechsel die Nutzung
beeinträchtigen.

## Zugriffsregeln

```php
$auth['deny_public_access'] = true;
$auth['only_admin_can_book'] = false;
$auth['admin_must_obey_policies'] = true;
```

Öffentlicher Kalender, Berichte, Kiosk und private Buchungen können
unterschiedliche Daten zeigen und müssen gemeinsam geprüft werden.

## Kalender und Oberfläche

```php
$default_view = 'week';
$weekstarts = 1;
$display_mincals = true;
$show_timeline = true;
$kiosk_mode_enabled = false;
```

Datums- und Zeitformate sind sprachabhängig. Beim Überschreiben einen
vollständigen `$datetime_formats`-Eintrag übernehmen.

## Buchungsregeln

Viele Regeln sind bereichsspezifisch und werden in der Datenbank gepflegt.
Globale Grenzen in einem beschrifteten Abschnitt sammeln und den fachlichen
Grund dokumentieren:

```php
// Maximal 20 zukünftige Buchungen pro Benutzer.
$max_per_interval_global_enabled['future'] = true;
$max_per_interval_global['future'] = 20;
```

Wiederholungen, mehrtägige Buchungen und Administratoren an den Grenzwerten
testen.

## E-Mail

```php
$mail_settings['admin_backend'] = 'smtp';
$mail_settings['from'] = 'mrbs@example.org';
$mail_settings['booker'] = true;

$smtp_settings['host'] = 'mail.example.org';
$smtp_settings['port'] = 587;
$smtp_settings['auth'] = true;
$smtp_settings['secure'] = 'tls';
$smtp_settings['username'] = 'mrbs@example.org';
$smtp_settings['password'] = 'dieses-passwort-ersetzen';
```

Zertifikatsprüfung eingeschaltet lassen. Siehe
[E-Mail-Benachrichtigungen](email.md).

## Sprache und eigene Texte

Eine feste Sprache nur setzen, wenn Browsererkennung nicht geeignet ist:

```php
$default_language_tokens = 'de';
```

Texte upgradesicher überschreiben:

```php
$vocab_override['en']['mrbs'] = 'Resource Booking';
$vocab_override['de']['mrbs'] = 'Ressourcenbuchung';
$vocab_override['fr']['mrbs'] = 'Réservation de ressources';
$vocab_override['es']['mrbs'] = 'Reserva de recursos';
```

Der vollständige Ablauf steht unter
[Texte und Übersetzungen](text-and-translations.md).

## Eigene Felder

```php
$vocab_override['de']['room.coffee_machine'] = 'Kaffeemaschine';
$select_options['entry.catering'] = array(
    'c' => 'Kaffee',
    's' => 'Sandwiches',
    'h' => 'Warmes Essen'
);
$is_mandatory_field['entry.catering'] = true;
$is_private_field['entry.refreshments'] = true;
```

Zuerst die Datenbankspalten anlegen. Ein eigenes Feld in `entry` benötigt eine
identische Spalte in `repeat`.
Unter [Eigene Felder](custom-fields.md) stehen Typen, SQL-Beispiele,
Validierung, Datenschutz, Reihenfolge und Prüfungen.

## Geheimnisse auslagern

Eingebundene Dateien müssen einen absoluten Pfad verwenden:

```php
require '/etc/mrbs/database-secrets.php';
```

Alternativ können Umgebungsvariablen explizit gelesen werden:

```php
$db_password = getenv('MRBS_DB_PASSWORD');
```

Fehlende Pflichtwerte müssen erkannt werden. Geheimdateien gehören außerhalb
des Webroots.

## Multisite

```php
$multisite = true;
$db_tbl_prefix = 'berlin_';
```

Jede Site benötigt mindestens getrennte Tabellen. Auch Authentifizierung,
Mail und Theme können sitespezifisch überschrieben werden. Siehe
[Multisite](../operations/multisite.md).

## Debugging

Debugausgabe nur kurzfristig und nicht öffentlich aktivieren. Zugangsdaten
niemals loggen:

```php
$auth['log_credentials'] = false;
```

## Upgradesicher pflegen

1. Aktive Konfiguration sichern.
2. Mit der neuen `config.inc.php-sample` beginnen.
3. Alte Überschreibungen mit neuen Vorgaben vergleichen.
4. Nur beabsichtigte Werte übertragen.
5. Gemeldete veraltete Variablen entfernen.
6. Syntax und Funktionen prüfen.

## Prüfliste

```console
php -l /var/www/mrbs/config.inc.php
```

Danach Version und Datenbank auf **Hilfe**, Tabellenpräfix, Zeitzone, Anmeldung,
Rechte, Buchungsregeln, E-Mail, Berichte, Export, Kiosk und Multisite prüfen.
Logs dürfen keine Passwörter oder privaten Buchungsdaten enthalten.

## Empfohlene Dateistruktur

Die Datei sollte kurz, thematisch gruppiert und bei nicht offensichtlichen
Überschreibungen mit dem fachlichen Grund kommentiert bleiben.

```php
<?php
declare(strict_types=1);
namespace MRBS;

// Zeitzone
$timezone = 'Europe/Berlin';
$url_base = "https://example.org/mrbs";

// Datenbank
$dbsys = 'mysql';

// Authentifizierung
$auth['type'] = 'db';
$auth['session'] = 'php';
```
