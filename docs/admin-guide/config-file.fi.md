# `config.inc.php` perusteellisesti

`web/config.inc.php` on MRBS-asennuksen oma määritystiedosto. Se määrittää sivustokohtaisen toiminnan ja sisältää yleensä arkaluontoisia tunnistetietoja. Käsittele sitä tuotantoympäristön määrityksenä, älä sovelluksen lähdetiedostona.

## Luo tiedosto

MRBS:n mukana toimitetaan `web/config.inc.php-sample`, mutta tarkoituksellisesti ei aktiivista `config.inc.php`-tiedostoa.

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Aloita saman MRBS-version mallitiedostosta. Älä siirrä vanhaa mallia muuttamattomana uuteen versioon.

## Miten määritykset ladataan

Jaettu bootstrap lataa kokoonpanon tässä järjestyksessä:

1. `systemdefaults.inc.php`
2. `areadefaults.inc.php`
3. `config.inc.php`
4. `site_config.inc`
5. sisäinen validointi ja yhteensopivuuden käsittely

Myöhemmät määritykset ohittavat aikaisemmat. Siksi lyhyt `config.inc.php` voi ohittaa sovelluksen oletusarvot ilman, että julkaisun tiedostoja muutetaan.

```mermaid
flowchart LR
  System[System defaults] --> Area[New-area defaults]
  Area --> Local[config.inc.php]
  Local --> Site[Site-specific config]
  Site --> Check[Validation and compatibility]
```

!!! important

    Tietokantaan jo tallennettuja alueasetuksia muokataan kohdassa **Huoneet**. Tiedoston `areadefaults.inc.php` muuttaminen tai tiedostossa `config.inc.php` tehty ohitus ei päivitä olemassa olevia alueita.

## PHP-syntaksi

Määritystiedosto on suoritettavaa PHP-koodia. Jokainen lause päättyy puolipisteeseen. Merkkijonoissa voi käyttää yksin- tai kaksinkertaisia lainausmerkkejä:

```php
$timezone = 'Europe/Berlin';
$default_view = "week";
$kiosk_mode_enabled = false;
$search["count"] = 30;
```

Käytä PHP:n oikeita totuusarvoja, älä merkkijonoja:

```php
$mail_settings['disabled'] = false;   // Correct
$mail_settings['disabled'] = "false"; // Wrong: this is a non-empty string
```

Taulukoissa voi käyttää kumpaa tahansa PHP:n tukemaa syntaksia:

```php
$auth['admin'] = array('alice', 'bob');
$report_open_areas = [1, 3];
```

Älä lisää lopputunnistetta `?>`. Se voi aiheuttaa vahingossa tulosteita ja rikkoa otsikoita tai evästeitä.

## Minimiasetukset

Uusi sivusto tarvitsee yleensä huoneen aikavyöhykkeen ja tietokantayhteyden:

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

Tallenna `$db_login` ja `$db_password` tiedostoon verkkojuuren ulkopuolelle. Lataa tiedosto kohdassa [`config.inc.php`](../getting-started/installation.md) käyttäen absoluuttista polkua.

Käytä aikavyöhykettä, jossa huoneet sijaitsevat. Se voi poiketa palvelimen aikavyöhykkeestä.

## Tietokannan määritykset

### Valitse tietokanta

```php
$dbsys = 'mysql'; // MySQL or MariaDB
```

tai:

```php
$dbsys = 'pgsql'; // PostgreSQL
```

### Yhteyden käyttäytyminen

Ohjaimesta riippuen `localhost` voi käyttää Unix-pistoketta. Pakota MySQL käyttämään TCP-yhteyttä antamalla osoitteeksi `127.0.0.1`. Muun kuin oletusportin voi määrittää erikseen:

```php
$db_host = '127.0.0.1';
$db_port = 3306;
```

Useita skeemoja käyttävissä PostgreSQL-asennuksissa voidaan määrittää:

```php
$db_schema = 'public';
```

Taulukon etuliitteen on vastattava asennettua skeemaa:

```php
$db_tbl_prefix = 'mrbs_';
```

Pysyvät yhteydet ovat oletusarvoisesti poissa käytöstä. Ota ne käyttöön vasta, kun olet osoittanut niille todellisen tarpeen ja ymmärrät niiden yhteisvaikutuksen transaktioiden ja lukitusten kanssa.

## URL-osoitteen ja käänteisen välityspalvelimen asetukset

Kun käytössä on `db`, salasanan palautus edellyttää, että `$url_base` sisältää koko julkisen URL-osoitteen protokollasta palvelinnimeen ja polkuun. Muuten linkki piilotetaan ja pyynnöt ohjataan kirjautumissivulle.

MRBS muodostaa URL-osoitteensa yleensä pyynnön tiedoista. Jos käänteinen välityspalvelin, polun etuliite tai epätavallinen virtuaalipalvelinmääritys tekee tästä epäluotettavaa, kopioi tarvittavat URL-asetukset tiedostosta `systemdefaults.inc.php` ja määritä julkinen perusosoite nimenomaisesti.

Ulkoisen URL-osoitteen on käytettävä käyttäjille näkyvää protokollaa ja palvelinnimeä. Määritä välityspalvelin välittämään luotetut protokolla- ja palvelintiedot ja hylkää epäluotetut Host-otsakkeet.

Kun olet muuttanut URL-osoitteen toimintaa, testaa:

- uudelleenohjaukset kirjautumisen jälkeen;
- linkit sähköpostissa;
- iCalendar URL-osoitteet;
- kioskien poistumislinkit;
- usean sivuston linkit; ja
- HTTP-to-HTTPS uudelleenohjaukset.

[Salasanan palautus](../authentication/database.md)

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

Älä kopioi mallikäyttäjiä tai salasanoja tuotantoon. Määritä järjestelmänvalvojan käyttöoikeudet nimenomaisesti ja testaa sekä tavallisen käyttäjän että järjestelmänvalvojan kirjautuminen. Katso [Todennus](../authentication/index.md).

```php
$auth['session_php']['user_refresh_interval'] = 24 * 3600;
$auth['session_php']['use_internal_php_handler'] = false;
```

Ensimmäinen pyyntö 24 tunnin jälkeen päivittää profiilin. Arvo 0 poistaa päivityksen käytöstä. Kun käytössä on PHP:n sisäinen käsittelijä, MRBS ei salaa istuntotietoja.

### Evästeistunnot {#session-cookie}

`$auth['session'] = 'cookie'`

Jos `$auth['session_cookie']['secret']` puuttuu, on tyhjä tai sisältää vanhan oletusarvon, MRBS luo satunnaisen allekirjoitusavaimen ja tallentaa sen tietokantaan. Käyttäjien on kirjauduttava uudelleen.

Asetus `$auth['session_cookie']['include_ip']` toimii nyt. Oletusarvolla `true` IP-osoitteen muutos edellyttää uutta kirjautumista. Valitse `false` vain, jos usein vaihtuva osoite hankaloittaa käyttöä.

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

Päivämäärien ja kellonaikojen muotoilu noudattaa maa-asetusta. Kun ohitat muodon, kopioi koko tarvittava `$datetime_formats`-merkintä sen sijaan, että muodostaisit sen osittain uudelleen.

## Varaussäännöt

Monet varaussäännöt ovat aluekohtaisia, ja niitä hallitaan tietokannassa. Yleiset asetukset voivat asettaa alueiden välisiä rajoja tai rajata toimintoja.

Pidä käytäntöjen ohitukset yhdessä selkeästi merkityssä osiossa ja dokumentoi liiketoiminnan syy:

```php
// Facilities policy: every user may hold at most 20 future bookings.
$max_per_interval_global_enabled['future'] = true;
$max_per_interval_global['future'] = 20;
```

Testaa toistuvia, monipäiväisiä ja järjestelmänvalvojan varauksia käytäntörajalla.

## Sähköposti

Valitse lähetystapa ja määritä lähettäjä, vastaanottajat, ilmoituksia aiheuttavat tapahtumat sekä tiedonsiirto:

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

`$vocab_override` säilyttää paikalliset sanamuodot päivitysten yhteydessä. Koko työnkulku kuvataan luvussa [Teksti ja käännökset](text-and-translations.md).

## Mukautetut kentät

Mukautetuille tietokantasarakkeille voidaan määrittää nimet ja ominaisuudet asetuksissa:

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

Tietokantamuutokset on tehtävä ensin. `entry`-taulun mukautettu sarake edellyttää samanlaista saraketta `repeat`-tauluun. Tuetut tyypit, skeemaesimerkit, tarkistukset, yksityisyys, kenttien järjestys ja testaus kuvataan luvussa [Mukautetut kentät](custom-fields.md).

## Lue arkaluontoiset arvot toisesta tiedostosta

`config.inc.php` voi sisältää toisen tiedoston, mutta polun on oltava absoluuttinen:

```php
require '/etc/mrbs/database-secrets.php';
```

Sisällytettävän tiedoston tulee palauttaa tai määrittää vain odotetut arvot, ja PHP-prosessilla on oltava siihen lukuoikeus. Säilytä tiedosto verkkopalvelimen julkisen hakemiston ulkopuolella.

Ympäristömuuttujat voidaan lukea myös eksplisiittisesti:

```php
$db_password = getenv('MRBS_DB_PASSWORD');
```

Tarkista, että pakollinen arvo on olemassa, äläkä hyväksy tyhjää arkaluontoista arvoa huomaamatta.

## Monisivusto

Monisivustotila käyttää yleisiä määrityksiä sekä hakemistossa `sites/<site>/` olevia sivustokohtaisia määrityksiä. Jokainen sivusto tarvitsee vähintään oman taulukon etuliitteen:

```php
$multisite = true;
$db_tbl_prefix = 'berlin_';
```

Todennus-, sähköposti-, teema- ja muut asetukset voivat vaihdella sivustoittain. Katso [Monisivusto](../operations/multisite.md).

## Virheenkorjaus

Ota virheenkorjaus käyttöön vain tilapäisesti äläkä koskaan näytä sen tulosteita epäluotetuille käyttäjille. Integraation virheenkorjaustuloste voi sisältää hakemistotietoja, pyyntöotsakkeita, sähköpostipalvelimen tietoja tai henkilötietoja.

Pidä tunnistetietojen kirjaaminen pois käytöstä:

```php
$auth['log_credentials'] = false;
```

## Päivitysturvallinen huolto

Toimi jokaisen MRBS-päivityksen yhteydessä näin:

1. Varmuuskopioi aktiiviset asetukset.
2. Aloita uuden julkaisun tiedostosta `config.inc.php-sample`.
3. Vertaa vanhoja ohituksia uusiin oletusarvoihin.
4. Siirrä vain tarkoitukselliset asetukset.
5. Poista yhteensopivuustarkistuksista ilmoittamat vanhentuneet muuttujat.
6. Suorita syntaksin vahvistus ja toiminnalliset testit.

Älä kopioi kaikkia vanhoja oletusasetuksia uuteen määritykseen. Se peittää uudet oletusarvot ja vaikeuttaa myöhempiä päivityksiä.

## Vahvistuksen tarkistuslista

```console
php -l /var/www/mrbs/config.inc.php
```

Tarkista sitten:

- sovellus- ja tietokantaversiot sivulla **Ohje**;
- tietokantayhteys ja taulukon etuliite;
- huoneen aikavyöhyke ja kesäaika;
- kirjautuminen, uloskirjautuminen, vanheneminen ja järjestelmänvalvojan kartoitus;
- julkiset ja yksityiset näkymät;
- varausten luominen, muokkaaminen, poistaminen ja toistaminen sekä varauskäytäntöjen rajat;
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

Jokaisen ei-ilmeisen ohituksen tulee selittää, miksi asennus tarvitsee sitä.
