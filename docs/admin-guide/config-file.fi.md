# `config.inc.php` perusteellisesti

`web/config.inc.php` on asennuksen omistama määritystiedosto osoitteelle MRBS. Se sisältää sivustokohtaisen toiminnan ja sisältää yleensä salaisuuksia. Käsittele sitä tuotantokokoonpanona, ei sovelluksen lähdetiedostona.

## Luo tiedosto

MRBS lähettää `web/config.inc.php-sample`, mutta ei tarkoituksella lähetä aktiivista numeroa `config.inc.php`.

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Aloita näytteestä samasta julkaisusta MRBS. Älä kuljeta vanhaa näytettä eteenpäin muuttumattomana.

## Kuinka kokoonpano ladataan

Jaettu bootstrap lataa kokoonpanon tässä järjestyksessä:

1. `systemdefaults.inc.php`
2. `areadefaults.inc.php`
3. `config.inc.php`
4. `site_config.inc`
5. sisäinen validointi ja yhteensopivuuden käsittely

Myöhemmät tehtävät ohittavat aikaisemmat tehtävät. Tästä syystä lyhyt `config.inc.php` voi korvata sovelluksen oletusasetukset muuttamatta julkaisutiedostoja.

```mermaid
flowchart LR
  System[System defaults] --> Area[New-area defaults]
  Area --> Local[config.inc.php]
  Local --> Site[Site-specific config]
  Site --> Check[Validation and compatibility]
```

!!! important

    Tietokantaan jo tallennettuja pinta-ala-arvoja muokataan kohdassa **Huoneet**. Muuttaminen `areadefaults.inc.php` tai ohitus kohdassa `config.inc.php` ei kirjoita olemassa olevia alueita uudelleen.

## PHP syntaksi

Kokoonpano on suoritettava PHP. Jokainen lause päättyy puolipisteeseen. Merkkijonot voivat käyttää yksi- tai kaksoislainausmerkkejä:

```php
$timezone = 'Europe/Berlin';
$default_view = "week";
$kiosk_mode_enabled = false;
$search["count"] = 30;
```

Käytä oikeita PHP booleaneja, älä merkkijonoja:

```php
$mail_settings['disabled'] = false;   // Correct
$mail_settings['disabled'] = "false"; // Wrong: this is a non-empty string
```

Taulukot voivat käyttää jompaakumpaa tuettua syntaksia PHP:

```php
$auth['admin'] = array('alice', 'bob');
$report_open_areas = [1, 3];
```

Älä lisää lopputunnistetta `?>`. Se voi aiheuttaa vahingossa tulosteita ja rikkoa otsikoita tai evästeitä.

## Minimiasetukset

Uusi sivusto tarvitsee yleensä huoneen aikavyöhykkeen ja tietokantayhteyden:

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

Käytä aikavyöhykettä, jossa huoneet sijaitsevat. Se voi poiketa palvelimen aikavyöhykkeestä.

## Tietokannan konfigurointi

### Valitse tietokanta

```php
$dbsys = 'mysql'; // MySQL or MariaDB
```

tai:

```php
$dbsys = 'pgsql'; // PostgreSQL
```

### Yhteyden käyttäytyminen

`localhost` voi valita Unix-liittimen ohjaimesta riippuen. Käytä `127.0.0.1` pakottaaksesi TCP:n MySQL:lle. Epästandardi portti voidaan määrittää erikseen:

```php
$db_host = '127.0.0.1';
$db_port = 3306;
```

PostgreSQL asennukset, joissa on useita skeemoja, voivat asettaa:

```php
$db_schema = 'public';
```

Taulukon etuliite on vastattava asennettua mallia:

```php
$db_tbl_prefix = 'mrbs_';
```

Pysyvät yhteydet ovat oletuksena pois käytöstä. Ota ne käyttöön vasta, kun olet mitannut todellisen tarpeen ja ymmärtänyt niiden vuorovaikutuksen tapahtumien ja lukkojen kanssa.

## URL-osoite ja käänteinen välityspalvelinasetukset

MRBS saa yleensä URL-osoitteensa pyynnöstä. Kun käänteinen välityspalvelin, polun etuliite tai epätavallinen virtuaaliisäntäasetus tekee tästä epäluotettavaa, kopioi asianmukaiset URL-asetukset osoitteesta `systemdefaults.inc.php` ja määritä selkeä julkinen kanta.

Ulkoisen URL-osoitteen on käytettävä käyttäjien näkemää mallia ja isäntää. Määritä välityspalvelin välittämään luotettavaa mallia ja isäntätietoja ja hylkää epäluotetut isäntäotsikot.

Kun olet muuttanut URL-osoitteen toimintaa, testaa:

- uudelleenohjaukset kirjautumisen jälkeen;
- linkit sähköpostissa;
- iCalendar URL-osoitteet;
- kioskien poistumislinkit;
- usean sivuston linkit; ja
- HTTP-to-HTTPS uudelleenohjaukset.

## Todennus ja istunnot

Todennus vahvistaa henkilöllisyyden; istuntomenetelmä saa ja säilyttää sen.

```php
$auth["type"] = "db";
$auth["session"] = "php";
```

Ulkoiset järjestelmät lisäävät omat asetukset, esimerkiksi:

```php
$auth["type"] = "ldap";
$auth["session"] = "php";
```

Älä kopioi mallikäyttäjiä tai salasanoja tuotantoon. Karttaa järjestelmänvalvojan käyttöoikeudet ja testaa sekä normaalia käyttäjää että järjestelmänvalvojaa. Katso [Todennus](../authentication/index.md).

## Kulunvalvonta

Kohdan `$auth` asetukset hallitsevat julkista näkyvyyttä ja etuoikeutettua varauskäyttäytymistä:

```php
$auth['deny_public_access'] = true;
$auth['only_admin_can_book'] = false;
$auth['admin_must_obey_policies'] = true;
```

Tarkista yhdessä liittyvät asetukset. Julkinen kalenteri, julkinen raportti, kioski ja yksityinen varaus voivat paljastaa erilaisia ​​tietoja.

## Kalenteri ja käyttöliittymä

Yleisiä maailmanlaajuisia ohituksia ovat:

```php
$default_view = 'week';
$weekstarts = 1;                 // Monday
$display_mincals = true;
$show_timeline = true;
$kiosk_mode_enabled = false;
```

Päivämäärän ja kellonajan muotoilu on paikallinen. Kopioi koko asiaankuuluva merkintä `$datetime_formats`, kun ohitat muodon sen osittaisen rekonstruoinnin sijaan.

## Varaussäännöt

Monet varaussäännöt kuuluvat alueelle ja niitä hallinnoidaan tietokannassa. Yleiset asetukset voivat asettaa rajoja eri alueille tai rajoittaa ominaisuuksia.

Pidä käytäntöjen ohitukset yhdessä selkeästi merkityssä osiossa ja dokumentoi liiketoiminnan syy:

```php
// Facilities policy: every user may hold at most 20 future bookings.
$max_per_interval_global_enabled['future'] = true;
$max_per_interval_global['future'] = 20;
```

Testaa toistuvia, monipäiväisiä ja järjestelmänvalvojan varauksia käytäntörajalla.

## Sähköposti

Valitse taustajärjestelmä ja määritä lähettäjä, vastaanottajat, tapahtumat ja siirto:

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

Pidä varmenteen vahvistus käytössä. Katso [Sähköposti-ilmoitukset](email.md).

## Kieli ja paikallinen sanamuoto

Aseta kiinteä oletuskieli vain, jos selainneuvottelu ei sovellu:

```php
$default_language_tokens = 'de';
```

Ohita yksittäiset tunnisteet muokkaamatta `web/lang/lang.*`:

```php
$vocab_override['en']['mrbs'] = 'Resource Booking';
$vocab_override['de']['mrbs'] = 'Ressourcenbuchung';
$vocab_override['fr']['mrbs'] = 'Réservation de ressources';
$vocab_override['es']['mrbs'] = 'Reserva de recursos';
```

`$vocab_override`-koodin käyttäminen säilyttää paikallisen sanamuodon päivitysten aikana. Koko työnkulku on käsitelty numerossa [Teksti ja käännökset](text-and-translations.md).

## Mukautetut kentät

Mukautetut tietokantararakkeet voidaan nimetä ja muotoilla määrittämällä:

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

Tietokannan muutokset on tehtävä ensin. Muokattu sarake `entry` edellyttää identtistä saraketta `repeat`. Katso tuetut tyypit, malliesimerkit, validointi, yksityisyys, kenttäjärjestys ja testaus osoitteesta [Mukautetut kentät](custom-fields.md).

## Sisällytä salaisuudet toisesta tiedostosta

`config.inc.php` voi sisältää toisen tiedoston, mutta polun on oltava absoluuttinen:

```php
require '/etc/mrbs/database-secrets.php';
```

Mukana olevan tiedoston tulee palauttaa tai määrittää vain odotetut arvot, ja sen tulee olla PHP-ajoajan luettavissa. Pidä se verkkojuuren ulkopuolella.

Ympäristömuuttujat voidaan lukea myös eksplisiittisesti:

```php
$db_password = getenv('MRBS_DB_PASSWORD');
```

Tarkista, että vaadittu arvo on olemassa sen sijaan, että hyväksyisit hiljaa tyhjän salaisuuden.

## Monisivusto

Multisite käyttää yleistä määritystä sekä sivustokohtaista määritystä kohdassa `sites/<site>/`. Jokainen sivusto tarvitsee vähintään erillisen taulukon etuliitteen:

```php
$multisite = true;
$db_tbl_prefix = 'berlin_';
```

Todennus-, sähköposti-, teema- ja muut asetukset voivat vaihdella sivustoittain. Katso [Monisivusto](../operations/multisite.md).

## Virheenkorjaus

Ota virheenkorjaus käyttöön vain tilapäisesti äläkä koskaan paljasta sitä epäluotettaville käyttäjille. Integraatiokohtainen virheenkorjaustulos voi sisältää hakemistotietoja, otsikoita, sähköpostipalvelimen tietoja tai henkilökohtaisia ​​tietoja.

Pidä tunnistetietojen kirjaaminen pois käytöstä:

```php
$auth['log_credentials'] = false;
```

## Päivitysturvallinen huolto

Jokainen MRBS-päivitys:

1. Varmuuskopioi aktiiviset asetukset.
2. Aloita uuden julkaisun numerosta `config.inc.php-sample`.
3. Vertaa vanhoja ohituksia uusiin oletusarvoihin.
4. Siirrä vain tarkoitukselliset asetukset.
5. Poista yhteensopivuustarkistuksista ilmoittamat vanhentuneet muuttujat.
6. Suorita syntaksin vahvistus ja toiminnalliset testit.

Vältä kopioimasta täydellisiä vanhoja oletusasetuksia uuteen kokoonpanoon; joka piilottaa uudet oletusasetukset ja vaikeuttaa myöhempiä päivityksiä.

## Vahvistuksen tarkistuslista

```console
php -l /var/www/mrbs/config.inc.php
```

Tarkista sitten:

- sovellus- ja tietokantaversiot osoitteessa **Ohje**;
- tietokantayhteys ja taulukon etuliite;
- huoneen aikavyöhyke ja kesäaika;
- kirjautuminen, uloskirjautuminen, vanheneminen ja järjestelmänvalvojan kartoitus;
- julkiset ja yksityiset näkymät;
- luoda, muokata, poistaa, toistaa ja käytäntörajoja;
- sähköpostin lähettäjä, vastaanottajat ja TLS;
- raportit, vienti, kioski ja monisivusto, jos niitä käytetään; ja
- lokit ilman salasanoja tai yksityisiä tietoja.

## Suositeltu tiedostoasettelu

Pidä tiedosto lyhyenä ja ryhmiteltynä:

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

Jokaisen ei-ilmeisen ohituksen tulee selittää, miksi asennus tarvitsee sitä.
