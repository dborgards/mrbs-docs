# `config.inc.php` v globino

`web/config.inc.php` je konfiguracijska datoteka posamezne namestitve MRBS. Določa vedenje spletnega mesta in navadno vsebuje občutljive podatke. Obravnavajte jo kot produkcijsko konfiguracijo, ne kot izvorno datoteko aplikacije.

## Ustvarite datoteko

MRBS pošilja `web/config.inc.php-sample`, vendar namenoma ne pošilja aktivnega `config.inc.php`.

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Začnite z vzorcem iz iste izdaje MRBS. Ne prenašajte starega vzorca naprej nespremenjenega.

## Kako se naloži konfiguracija

Skupni zagon naloži konfiguracijo v tem vrstnem redu:

1. `systemdefaults.inc.php`
2. `areadefaults.inc.php`
3. `config.inc.php`
4. `site_config.inc`
5. notranja validacija in obravnavanje združljivosti

Kasnejše dodelitve preglasijo prejšnje. Zato lahko kratek `config.inc.php` nadomesti privzete nastavitve aplikacije brez spreminjanja datotek izdaje.

```mermaid
flowchart LR
  System[System defaults] --> Area[New-area defaults]
  Area --> Local[config.inc.php]
  Local --> Site[Site-specific config]
  Site --> Check[Validation and compatibility]
```

!!! important

    Vrednosti površin, ki so že shranjene v bazi podatkov, se urejajo prek **Sobe**. Spreminjanje `areadefaults.inc.php` ali preglasitev v `config.inc.php` ne prepiše obstoječih področij.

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

Nizi lahko uporabljajo eno od podprtih sintaks PHP:

```php
$auth['admin'] = array('alice', 'bob');
$report_open_areas = [1, 3];
```

Ne dodajajte zaključne oznake `?>`. Lahko povzroči naključne izpise in prekine glave ali piškotke.

## Minimalne nastavitve

Novo spletno mesto običajno potrebuje časovni pas sobe in povezavo z bazo podatkov:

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

Shranite `$db_login` in `$db_password` v datoteko zunaj korenskega imenika spletnega mesta. Vključite jo v [`config.inc.php`](../getting-started/installation.md) z absolutno potjo.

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

Za ponastavitev gesla pri `db` v `$url_base` vnesite celoten javni URL s protokolom, gostiteljem in potjo. Sicer se povezava skrije, zahteve pa se preusmerijo na prijavo.

MRBS svoj URL običajno izpelje iz zahteve. Če je zaradi obratnega proxyja, predpone poti ali nenavadne nastavitve navideznega gostitelja to nezanesljivo, kopirajte ustrezne nastavitve URL-ja iz `systemdefaults.inc.php` in nastavite eksplicitno javno bazo.

Zunanji URL mora uporabljati shemo in gostitelja, ki ju vidijo uporabniki. Konfigurirajte proxy za posredovanje zaupanja vredne sheme in informacij o gostitelju ter zavrnitev nezaupljivih glav gostitelja.

Po spremembi obnašanja URL-ja preizkusite:

- preusmeritve po prijavi;
- povezave v e-pošti;
- iCalendar URL-ji;
- povezave za izhod iz kioska;
- večstranske povezave; in
- HTTP-na-HTTPS preusmeri.

[Ponastavitev gesla](../authentication/database.md)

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

```php
$auth['session_php']['user_refresh_interval'] = 24 * 3600;
$auth['session_php']['use_internal_php_handler'] = false;
```

Prva zahteva po 24 urah osveži profil. Interval 0 izklopi osveževanje. Z notranjim upravljalnikom PHP sistem MRBS ne šifrira sej.

### Seje s piškotki {#session-cookie}

`$auth['session'] = 'cookie'`

Če `$auth['session_cookie']['secret']` manjka, je prazen ali ima staro privzeto vrednost, MRBS ustvari naključen podpisni ključ in ga shrani v zbirko podatkov. Uporabniki se morajo znova prijaviti.

Nastavitev `$auth['session_cookie']['include_ip']` zdaj deluje. Pri privzeti vrednosti `true` sprememba naslova IP zahteva ponovno prijavo. Izberite `false` le, če pogoste spremembe naslova ovirajo dostop.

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

## Pravila rezervacije

Številna pravila rezervacij pripadajo področju in se upravljajo v bazi podatkov. Globalne nastavitve lahko naložijo omejitve na področjih ali omejijo zmogljivosti.

Preglasitve pravilnika hranite v enem jasno označenem razdelku in dokumentirajte poslovni razlog:

```php
// Facilities policy: every user may hold at most 20 future bookings.
$max_per_interval_global_enabled['future'] = true;
$max_per_interval_global['future'] = 20;
```

Preizkusite ponavljajoče se, večdnevne in skrbniške rezervacije na meji pravilnika.

## E-pošta

Izberite način pošiljanja ter nastavite pošiljatelja, prejemnike, dogodke in povezavo:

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

Omogočite preverjanje potrdila. Glej [E-poštna obvestila](email.md).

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

Uporaba `$vocab_override` ohranja lokalno besedilo med nadgradnjami. Celoten potek dela je zajet v [Besedilo in prevodi](text-and-translations.md).

## Polja po meri

Stolpce zbirke podatkov po meri je mogoče označiti in oblikovati s konfiguracijo:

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

Najprej je treba dokončati spremembe baze podatkov. Stolpec po meri `entry` zahteva identičen stolpec v `repeat`. Glejte [Polja po meri](custom-fields.md) za podprte vrste, primere shem, preverjanje, zasebnost, vrstni red polj in testiranje.

## Vključite skrivnosti iz druge datoteke

`config.inc.php` lahko vključuje drugo datoteko, vendar mora biti pot absolutna:

```php
require '/etc/mrbs/database-secrets.php';
```

Vključena datoteka mora vrniti ali dodeliti samo pričakovane vrednosti in biti berljiva v izvajalnem okolju PHP. Naj bo zunaj spletnega korena.

Spremenljivke okolja je mogoče prebrati tudi eksplicitno:

```php
$db_password = getenv('MRBS_DB_PASSWORD');
```

Preverite, ali zahtevana vrednost obstaja, namesto da tiho sprejmete prazno skrivnost.

## Multisite

Multisite uporablja globalno konfiguracijo in konfiguracijo, specifično za spletno mesto pod `sites/<site>/`. Vsako spletno mesto potrebuje najmanj izolirano predpono tabele:

```php
$multisite = true;
$db_tbl_prefix = 'berlin_';
```

Preverjanje pristnosti, pošta, tema in druge nastavitve se lahko razlikujejo glede na mesto. Glej [Multisite](../operations/multisite.md).

## Odpravljanje napak

Vedenje odpravljanja napak omogočite samo začasno in ga nikoli ne izpostavljajte uporabnikom, ki jim ne zaupate. Izhodni podatki za odpravljanje napak, specifični za integracijo, lahko vsebujejo podatke imenika, glave, podrobnosti poštnega strežnika ali osebne podatke.

Beleženje poverilnic naj bo onemogočeno:

```php
$auth['log_credentials'] = false;
```

## Vzdrževanje, varno za nadgradnjo

Za vsako nadgradnjo MRBS:

1. Varnostno kopirajte aktivno konfiguracijo.
2. Začnite z novo izdajo `config.inc.php-sample`.
3. Primerjajte stare preglasitve z novimi privzetimi nastavitvami.
4. Prenos samo namernih nastavitev.
5. Odstranite zastarele spremenljivke, o katerih poročajo preverjanja združljivosti.
6. Izvedite validacijo sintakse in funkcionalne teste.

Izogibajte se kopiranju vseh starih privzetih nastavitev v novo konfiguracijo; ki skrije nove privzete nastavitve in oteži poznejše nadgradnje.

## Kontrolni seznam za preverjanje veljavnosti

```console
php -l /var/www/mrbs/config.inc.php
```

Nato preverite:

- različice aplikacije in zbirke podatkov na **Help**;
- povezava z bazo podatkov in predpona tabele;
- časovni pas sobe in poletni čas;
- prijava, odjava, preslikava poteka in skrbnik;
- javni in zasebni pogledi;
- ustvarjanje, urejanje, brisanje, ponavljanje in meje pravilnika;
- pošiljatelj elektronske pošte, prejemniki in TLS;
- poročila, izvozi, kiosk in več mest, kjer se uporabljajo; in
- dnevnike brez gesel ali zasebnih podatkov.

## Priporočena postavitev datoteke

Naj bo datoteka kratka in združena:

```php
<?php
declare(strict_types=1);
namespace MRBS;

// Timezone
$timezone = 'Europe/Berlin';
$url_base = "https://example.org/mrbs";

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
