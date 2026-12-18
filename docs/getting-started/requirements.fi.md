# Vaatimukset

MRBS 1.13.3 on PHP-sovellus, joka käyttää MySQL-, MariaDB- tai PostgreSQL-tietokantaa. Valmistele sovelluspalvelin ja tietokanta ennen tiedostojen asentamista.

## Tuettu alusta

| Komponentti | Minimi | Suositeltava |
| --- | --- | --- |
| PHP | 7.2.5 | Tällä hetkellä tuettu PHP-versio |
| MySQL | 5.5.3 | 5.7.5 tai uudempi |
| MariaDB | Yhteensopiva MySQL-versio | 10.0.2 tai uudempi |
| PostgreSQL | 8.2 | Tällä hetkellä tuettu PostgreSQL-versio |
| Selain | Moderni selain | JavaScript käytössä |

MRBS voi toimia millä tahansa PHP:tä tukevalla verkkopalvelimella. Apache, nginx ja PHP-FPM sekä IIS ovat yleisiä vaihtoehtoja.

!!! note "Version laajuus"

    Nämä ovat vaatimukset, jotka on julkaistu kohdassa MRBS 1.13.3. Käyttöjärjestelmän ja tietokannan toimittaja saattaa vaatia uudempia tuettuja versioita.

Windows (`ext`, `nw`) · PHP 8.1.29+ / 8.2.20+ / 8.3.8+ / 8.4+ · [`AUTHENTICATION.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/AUTHENTICATION.md)

## PHP-laajennukset

Asenna käytettävän tietokannan laajennus sekä alla vaaditut ja suositellut laajennukset.

| Laajennus | Tila | Tarkoitus |
| --- | --- | --- |
| `iconv` | Pakollinen | Merkistömuunnokset ja kansainvälistäminen |
| `pdo_mysql` | Pakollinen MySQL/MariaDB:lle | Tietokantayhteys |
| `pdo_pgsql` | Pakollinen PostgreSQL:lle | Tietokantayhteys |
| `intl` | Suositeltava | Maa-asetuksen mukainen muotoilu ja lajittelu |
| `mbstring` | Suositeltava | Monitavuinen merkkijonojen käsittely |

Muut ominaisuudet voivat vaatia lisälaajennuksia. LDAP-todennus vaatii `ldap`-laajennuksen; IMAP-todennus vaatii `imap`-laajennuksen; ja joillakin integraatioilla on omat vaatimuksensa.

Tarkista komentorivillä käytössä oleva PHP-asennus:

```console
php --version
php --modules
```

Verkkopalvelin voi käyttää eri PHP-asennusta kuin komentorivi. Asennuksen jälkeen järjestelmänvalvoja näkee verkkosovelluksen käyttämän PHP-version ja ladatut laajennukset MRBS:n **Ohje**-sivulta.

## Pääsy tietokantaan

Luo:

- tyhjä tietokanta MRBS:lle;
- tietokantatili, jota MRBS käyttää ajon aikana; sekä
- tunnistetiedot, joilla on oikeus muuttaa skeemaa asennuksen ja päivitysten aikana.

Päivitystili voi olla erillinen heikomman etuoikeuden omaavasta ajonaikaisesta tilistä. Varmuuskopioi aina tietokanta ennen päivitystä.

## Ennen kuin jatkat

Sinun pitäisi tietää:

- varattavien huoneiden aikavyöhyke;
- käytätkö MySQL/MariaDB vai PostgreSQL;
- tietokannan isäntä, nimi, käyttäjätunnus ja salasana;
- julkinen URL-osoite, jossa MRBS tarjotaan; ja
- mitä [todennusmenetelmää](../authentication/index.md) aiot käyttää.

Jatka kohtaan [Asennus](installation.md).
