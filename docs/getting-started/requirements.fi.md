# Vaatimukset

MRBS 1.12.2 on PHP sovellus, jota tukevat MySQL, MariaDB tai PostgreSQL. Valmistele sovelluspalvelin ja tietokanta ennen tiedostojen asentamista.

## Tuettu alusta

| Komponentti | Minimi | Suositeltava |
| --- | --- | --- |
| PHP | 7.2.5 | Tällä hetkellä tuettu versio PHP |
| MySQL | 5.5.3 | 5.7.5 tai uudempi |
| MariaDB | Yhteensopiva versio MySQL | 10.0.2 tai uudempi |
| PostgreSQL | 8.2 | Tällä hetkellä tuettu versio PostgreSQL |
| Selain | Moderni selain | JavaScript käytössä |

MRBS voi toimia missä tahansa verkkopalvelimessa, jota PHP tukee. Apache, nginx ja PHP-FPM ja IIS ovat yleisiä valintoja.

!!! note "Version laajuus"

    Nämä ovat vaatimukset, jotka on julkaistu kohdassa MRBS 1.12.2. Käyttöjärjestelmän ja tietokannan toimittaja saattaa vaatia uudempia tuettuja versioita.

## PHP laajennukset

Asenna käytettävän tietokannan laajennus sekä alla vaaditut ja suositellut laajennukset.

| Laajennus | Tila | Tarkoitus |
| --- | --- | --- |
| `iconv` | Pakollinen | Hahmosarjan muuntaminen ja kansainvälistyminen |
| `pdo_mysql` | Vaaditaan tiedostolle MySQL/MariaDB | Tietokantayhteys |
| `pdo_pgsql` | Pakollinen numerolle PostgreSQL | Tietokantayhteys |
| `intl` | Suositeltava | Aluetietoinen muotoilu ja lajittelu |
| `mbstring` | Suositeltava | Monitavuinen merkkijonojen käsittely |

Muut ominaisuudet voivat vaatia lisälaajennuksia. LDAP todennusta tarvitaan `ldap`; IMAP-todennus vaatii `imap`; ja joillakin integraatioilla on omat vaatimuksensa.

Tarkista aktiivisen komentorivin PHP asennus seuraavasti:

```console
php --version
php --modules
```

Verkkopalvelin saattaa käyttää erilaista asennusta PHP. Asennuksen jälkeen järjestelmänvalvoja voi avata **Ohjeen** kohdassa MRBS nähdäkseen verkkosovelluksen käyttämän version PHP ja ladatut laajennukset.

## Pääsy tietokantaan

Luo:

- tyhjä tietokanta numerolle MRBS;
- tietokantatili MRBS, jota voidaan käyttää ajon aikana; ja
- valtuustiedot skeemamuutosoikeuksilla asennusta ja päivityksiä varten.

Päivitystili voi olla erillinen heikomman etuoikeuden omaavasta ajonaikaisesta tilistä. Varmuuskopioi aina tietokanta ennen päivitystä.

## Ennen kuin jatkat

Sinun pitäisi tietää:

- varattavien huoneiden aikavyöhyke;
- käytätkö MySQL/MariaDB vai PostgreSQL;
- tietokannan isäntä, nimi, käyttäjätunnus ja salasana;
- julkinen URL-osoite, jossa MRBS tarjotaan; ja
- jota [todennusmenetelmä](../authentication/index.md) aiot käyttää.

Jatka numerolla [Asennus](installation.md).
