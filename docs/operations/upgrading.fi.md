# Päivittäminen

Suunnittele MRBS-päivitys sovelluksen ja tietokannan muutoksena.

## Ennen päivitystä

1. Lue jokaisen ylitettävän version julkaisutiedot.
2. Varmuuskopioi tietokanta ja varmista, että se voidaan palauttaa.
3. Varmuuskopioi `config.inc.php`, mukautetut teemat, sivuston UKK-tiedostot ja muut paikalliset muutokset.
4. Tallenna nykyinen PHP, tietokanta, todennus ja sähköpostiasetukset.
5. Varaa tuotantojärjestelmien huoltoikkuna.

!!! warning

    Älä korvaa vanhaa asennusta olettaen, että paikalliset muutokset säilyvät. Vertaa asetuksiasi uuteen mallitiedostoon ja ota tarkoitukselliset ohitukset uudelleen käyttöön.

## 1.14.1 → 1.14.2 {#cookie-upgrade}

[MRBS 1.14.2:n julkaisutiedot](../reference/release-notes.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

[Evästeistunnot](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

- Jos `$auth['session_cookie']['secret']` puuttuu, on tyhjä tai sisältää vanhan oletusarvon, MRBS luo satunnaisen allekirjoitusavaimen ja tallentaa sen tietokantaan. Käyttäjien on kirjauduttava uudelleen.
- Asetus `$auth['session_cookie']['include_ip']` toimii nyt. Oletusarvolla `true` IP-osoitteen muutos edellyttää uutta kirjautumista. Valitse `false` vain, jos usein vaihtuva osoite hankaloittaa käyttöä.

## 1.14.0 → 1.14.1 {#calendar-url}

**Kalenterin tuonti URL-osoitteesta**

Käytä lopullista HTTP- tai HTTPS-osoitetta. Palvelinnimi saa viitata vain julkisiin IP-osoitteisiin, ja verkkopalvelimen on saatava suora yhteys kohteeseen. MRBS ei seuraa uudelleenohjauksia.

Lataa intranetissä tai yksityisessä osoitteessa oleva kalenteri ja tuo se tiedostona.

## 1.13.x → 1.14.0

- Poista tiedoston `checklang.php` vanhat kopiot verkkohakemistosta. Suorita [`check_language.php`](../admin-guide/text-and-translations.md) testikopiossa. Vain luettelossa `$auth['check_language_users']` mainitut ylläpitäjät voivat käyttää sitä.
- Menetelmä [`config`](../authentication/index.md) ei enää sisällä esimerkkitilejä. Määritä omat käyttäjät tiedoston `config.inc.php` kohdassa `$auth['user']`.
- Salasanalla tehtävä [LDAP](../authentication/ldap.md)-todennus vaatii oletuksena LDAPS- tai StartTLS-yhteyden. Jos StartTLS epäonnistuu, yhteys hylätään aina.
- [POP3](../authentication/external.md#pop3):n USER/PASS-todennus vaatii oletuksena salatun yhteyden.
- Todennettu [SMTP](../admin-guide/email.md) vaatii oletuksena TLS-salauksen. Jos `$smtp_settings['secure']` on tyhjä, käytössä on STARTTLS.

!!! warning

    Pidä nämä poikkeukset pois käytöstä. Muuten salasanat voivat näkyä verkossa.

    ```php
    $ldap_allow_insecure_auth = false;
    $pop3_allow_insecure_auth = false;
    $smtp_settings['allow_insecure_auth'] = false;
    ```

## 1.12.x → 1.13.x

Kun käytössä on `db`, salasanan palautus edellyttää, että `$url_base` sisältää koko julkisen URL-osoitteen protokollasta palvelinnimeen ja polkuun. Muuten linkki piilotetaan ja pyynnöt ohjataan kirjautumissivulle.

```php
$url_base = "https://example.org/mrbs";
```

- Anna välilyöntejä sisältävät argumentit taulukkona menetelmissä `ext` ja `nw`. Merkkijonot jaetaan tyhjemerkkien kohdalta myös lainausmerkkien sisällä.
- CSV-vienti lisää heittomerkin tekstin eteen, jos teksti alkaa merkillä `=`, `+`, `-`, `@`, `TAB`, `CR`. Numerot eivät muutu.
- Poista `$clipped`. Kuukausinäkymä käyttää edelleen asetusta `$clipped_month`.

[Ulkoinen ohjelma](../authentication/external.md) · [Haku ja raportit](../user-guide/search-and-reports.md)

## Vaihda sovellustiedostot

Asenna hakemiston `web/` sisältö uuteen hakemistoon. Vanhan hakemiston päälle asennettaessa voi jäädä vanhentuneita tiedostoja.

Erityisesti:

- aloita uuden julkaisun tiedostosta `config.inc.php-sample`;
- siirrä tarvittavat arvot vanhasta tiedostosta `config.inc.php`;
- käytä uudelleen mukautettuja teemoja ja UKK-sisältöä tarkoituksella; ja
- älä korvaa uusia oletustiedostoja vanhoilla kopioilla.

## Tietokannan päivitys

Vakioskeeman versio on edelleen 82. Älä suorita asennuskomentosarjoja uudelleen.

MRBS päivittää tuetut historialliset skeemat automaattisesti, kun sovellus suoritetaan ensimmäisen kerran. Se voi pyytää tietokannan valtuustietoja, joilla on oikeus muuttaa taulukoita.

Käytä erillistä päivitystiliä, jos normaali ajonaikainen tili ei voi muuttaa skeemaa.

## Vahvistus

Tarkista palautusviestin linkin palvelinnimi ja polku. Varaa sama tila samaksi ajaksi yhtä aikaa kahdessa istunnossa. Vain yhden varauksen tulee onnistua.

Testaa päivityksen jälkeen:

- kirjautuminen ja uloskirjautuminen;
- järjestelmänvalvojan käyttöoikeudet;
- päivä-, viikko- ja kuukausinäkymät;
- varausten luominen, muokkaaminen ja poistaminen;
- toistuvat varaukset;
- hyväksyntä ja rekisteröinti, jos mahdollista;
- haku, raportit ja vienti;
- sähköpostin toimitus; ja
- todennus- ja integraatiopolut, kuten LDAP, SAML tai sisällönhallintajärjestelmän kirjautuminen.

Tarkista järjestelmänvalvojan **Ohje**-sivulta odotetut MRBS- ja malliversiot.

## Palautus

Palautus vaatii sekä aiemmat sovellustiedostot että yhteensopivan tietokannan varmuuskopion. Vain tiedostojen palauttaminen voi jättää vanhan sovelluksen liitettynä uudempaan skeemaan.
