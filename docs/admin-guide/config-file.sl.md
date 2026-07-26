# `config.inc.php` v globino

`web/config.inc.php` is the installation-owned configuration file for MRBS. It contains site-specific behavior and usually contains secrets. Treat it as production configuration, not as an application source file.

## Create the file

MRBS ships `web/config.inc.php-sample`, but deliberately does not ship an active `config.inc.php`.

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Start with the sample from the same MRBS release. Ne prenašajte starega vzorca naprej nespremenjenega.

## Kako se naloži konfiguracija

The shared bootstrap loads configuration in this order:

1. `systemdefaults.inc.php`
2. `areadefaults.inc.php`
3. `config.inc.php`
4. `site_config.inc`
5. notranja validacija in obravnavanje združljivosti

Kasnejše dodelitve preglasijo prejšnje. This is why a short `config.inc.php` can replace application defaults without modifying release files.

```mermaid
flowchart LR
  System[System defaults] --> Area[New-area defaults]
  Area --> Local[config.inc.php]
  Local --> Site[Site-specific config]
  Site --> Check[Validation and compatibility]
```

!!! important

    Area values already stored in the database are edited through **Rooms**. Changing `areadefaults.inc.php` or an override in `config.inc.php` does not rewrite existing areas.

## PHP sintaksa

Konfiguracija je izvedljiva PHP. Vsaka izjava se konča s podpičjem. Nizi lahko uporabljajo enojne ali dvojne narekovaje:

```php
$timezone = 'Europe/Berlin';
$default_view = "week";
$kiosk_mode_enabled = false;
$search["count"] = 30;
```

Uporabite prave logične vrednosti PHP, ne nizov:

```php
$mail_settings['disabled'] = false;   // Correct
$mail_settings['disabled'] = "false"; // Wrong: this is a non-empty string
```

Arrays can use either supported PHP syntax:

```php
$auth['admin'] = array('alice', 'bob');
$report_open_areas = [1, 3];
```

Ne dodajajte zaključne oznake `?>`. It can introduce accidental output and break headers or cookies.

## Minimalne nastavitve

A new site normally needs a room timezone and database connection:

```php
$timezone = 'Europe/Berlin';

$dbsys = 'mysql';
$db_host = 'localhost';
$db_database = 'mrbs';
$db_login = 'mrbs';
$db_password = 'replace-this-password';
$db_tbl_prefix = 'mrbs_';
$db_persist = false;
```

Uporabite časovni pas, kjer se nahajajo sobe. Lahko se razlikuje od časovnega pasu strežnika.

## Konfiguracija baze podatkov

### Izberite bazo podatkov

```php
$dbsys = 'mysql'; // MySQL or MariaDB
```

ali:

```php
$dbsys = 'pgsql'; // PostgreSQL
```

### Vedenje povezave

`localhost` lahko izbere vtičnico Unix glede na gonilnik. Uporabite `127.0.0.1`, da vsilite TCP za MySQL. Nestandardna vrata je mogoče določiti ločeno:

```php
$db_host = '127.0.0.1';
$db_port = 3306;
```

PostgreSQL namestitve z več shemami lahko nastavijo:

```php
$db_schema = 'public';
```

Predpona tabele se mora ujemati z nameščeno shemo:

```php
$db_tbl_prefix = 'mrbs_';
```

Trajne povezave so privzeto onemogočene. Omogočite jih šele po merjenju resnične potrebe in razumevanju njihove interakcije s transakcijami in zaklepanji.

## Nastavitve URL-ja in povratnega posrednika

MRBS svoj URL običajno izpelje iz zahteve. Če je zaradi obratnega proxyja, predpone poti ali nenavadne nastavitve navideznega gostitelja to nezanesljivo, kopirajte ustrezne nastavitve URL-ja iz `systemdefaults.inc.php` in nastavite eksplicitno javno bazo.

Zunanji URL mora uporabljati shemo in gostitelja, ki ju vidijo uporabniki. Konfigurirajte proxy za posredovanje zaupanja vredne sheme in informacij o gostitelju ter zavrnitev nezaupljivih glav gostitelja.

Po spremembi obnašanja URL-ja preizkusite:

- preusmeritve po prijavi;
- links in email;
- iCalendar URL-ji;
- kiosk exit links;
- večstranske povezave; in
- HTTP-na-HTTPS preusmeri.

## Avtentikacija in seje

Avtentikacija preverja identiteto; metoda seje jo pridobi in obdrži.

```php
$auth["type"] = "db";
$auth["session"] = "php";
```

Zunanji sistemi dodajo lastne nastavitve, na primer:

```php
$auth["type"] = "ldap";
$auth["session"] = "php";
```

Ne kopirajte vzorčnih uporabnikov ali gesel v produkcijo. Administratorski dostop zemljevida izrecno in preizkusite tako običajnega uporabnika kot skrbnika. Glej [Preverjanje pristnosti](../authentication/index.md).

## Nadzor dostopa

Nastavitve pod `$auth` nadzorujejo javno vidnost in privilegirano vedenje pri rezervaciji:

```php
$auth['deny_public_access'] = true;
$auth['only_admin_can_book'] = false;
$auth['admin_must_obey_policies'] = true;
```

Skupaj preglejte povezane nastavitve. Javni koledar, javno poročilo, kiosk in zasebna rezervacija lahko razkrijejo različne informacije.

## Koledar in vmesnik

Pogoste globalne preglasitve vključujejo:

```php
$default_view = 'week';
$weekstarts = 1;                 // Monday
$display_mincals = true;
$show_timeline = true;
$kiosk_mode_enabled = false;
```

Oblikovanje datuma in časa je odvisno od področnih nastavitev. Kopirajte celoten ustrezni vnos `$datetime_formats`, ko preglasite format, namesto da ga delno rekonstruirate.

## Booking rules

Številna pravila rezervacij pripadajo območju in se upravljajo v bazi podatkov. Globalne nastavitve lahko naložijo omejitve na območjih ali omejijo zmogljivosti.

Preglasitve pravilnika hranite v enem jasno označenem razdelku in dokumentirajte poslovni razlog:

```php
// Facilities policy: every user may hold at most 20 future bookings.
$max_per_interval_global_enabled['future'] = true;
$max_per_interval_global['future'] = 20;
```

Preizkusite ponavljajoče se, večdnevne in skrbniške rezervacije na meji pravilnika.

## E-pošta

Izberite zaledje in konfigurirajte pošiljatelja, prejemnike, dogodke in prevoz:

```php
$mail_settings['admin_backend'] = 'smtp';
$mail_settings['from'] = 'mrbs@example.org';
$mail_settings['booker'] = true;

$smtp_settings['host'] = 'mail.example.org';
$smtp_settings['port'] = 587;
$smtp_settings['auth'] = true;
$smtp_settings['secure'] = 'tls';
$smtp_settings['username'] = 'mrbs@example.org';
$smtp_settings['password'] = 'replace-this-password';
```

Omogočite preverjanje potrdila. See [E-poštna obvestila](email.md).

## Jezik in lokalno besedilo

Nastavite fiksni privzeti jezik samo, če pogajanje brskalnika ni primerno:

```php
$default_language_tokens = 'de';
```

Preglasite posamezne oznake brez urejanja `web/lang/lang.*`:

```php
$vocab_override['en']['mrbs'] = 'Resource Booking';
$vocab_override['de']['mrbs'] = 'Ressourcenbuchung';
$vocab_override['fr']['mrbs'] = 'Réservation de ressources';
$vocab_override['es']['mrbs'] = 'Reserva de recursos';
```

Using `$vocab_override` preserves local wording during upgrades. The complete workflow is covered in [Besedilo in prevodi](text-and-translations.md).

## Polja po meri

Custom database columns can be labelled and shaped through configuration:

```php
$vocab_override['en']['room.coffee_machine'] = 'Coffee machine';
$select_options['entry.catering'] = array(
    'c' => 'Coffee',
    's' => 'Sandwiches',
    'h' => 'Hot lunch'
);
$is_mandatory_field['entry.catering'] = true;
$is_private_field['entry.refreshments'] = true;
```

Najprej je treba dokončati spremembe baze podatkov. An `entry` custom column requires an identical column in `repeat`. See [Polja po meri](custom-fields.md) for supported types, schema examples, validation, privacy, field order, and testing.

## Include secrets from another file

`config.inc.php` can include another file, but the path must be absolute:

```php
require '/etc/mrbs/database-secrets.php';
```

The included file should return or assign only the expected values and be readable by the PHP runtime. Keep it outside the web root.

Environment variables can also be read explicitly:

```php
$db_password = getenv('MRBS_DB_PASSWORD');
```

Validate that a required value exists instead of silently accepting an empty secret.

## Multisite

Multisite uses global configuration plus a site-specific configuration under `sites/<site>/`. At minimum, every site needs an isolated table prefix:

```php
$multisite = true;
$db_tbl_prefix = 'berlin_';
```

Authentication, mail, theme, and other settings can differ by site. Glej [Multisite](../operations/multisite.md).

## Odpravljanje napak

Enable debug behavior only temporarily and never expose it to untrusted users. Integration-specific debug output can contain directory data, headers, mail server details, or personal information.

Keep credential logging disabled:

```php
$auth['log_credentials'] = false;
```

## Vzdrževanje, varno za nadgradnjo

For every MRBS upgrade:

1. Back up the active configuration.
2. Start from the new release's `config.inc.php-sample`.
3. Compare old overrides with new defaults.
4. Transfer only intentional settings.
5. Remove obsolete variables reported by compatibility checks.
6. Run syntax validation and functional tests.

Avoid copying the complete old defaults into the new configuration; ki skrije nove privzete nastavitve in oteži poznejše nadgradnje.

## Kontrolni seznam za preverjanje veljavnosti

```console
php -l /var/www/mrbs/config.inc.php
```

Nato preverite:

- različice aplikacije in zbirke podatkov na **Help**;
- database connection and table prefix;
- room timezone and daylight-saving behavior;
- prijava, odjava, preslikava poteka in skrbnik;
- public and private views;
- ustvarjanje, urejanje, brisanje, ponavljanje in meje pravilnika;
- email sender, recipients, and TLS;
- poročila, izvozi, kiosk in več mest, kjer se uporabljajo; in
- logs without passwords or private data.

## Recommended file layout

Keep the file short and grouped:

```php
<?php
declare(strict_types=1);
namespace MRBS;

// Timezone
$timezone = 'Europe/Berlin';

// Database
$dbsys = 'mysql';
// ...

// Authentication
$auth['type'] = 'db';
$auth['session'] = 'php';

// Site-specific overrides
// ...
```

Vsaka neočitna preglasitev mora pojasniti, zakaj jo namestitev potrebuje.
