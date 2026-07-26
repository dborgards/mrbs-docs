# Päivitys

Suunnittele MRBS-päivitys sovelluksen ja tietokannan muutoksena.

## Ennen päivitystä

1. Lue jokaisen ylitettävän version julkaisutiedot.
2. Varmuuskopioi tietokanta ja varmista, että se voidaan palauttaa.
3. Varmuuskopioi `config.inc.php`, mukautetut teemat, sivuston UKK-tiedostot ja muut paikalliset muutokset.
4. Tallenna nykyinen PHP, tietokanta, todennus ja sähköpostiasetukset.
5. Varaa tuotantojärjestelmien huoltoikkuna.

!!! warning

    Älä korvaa asennusta ja oleta, että paikalliset muutokset säilyvät. Vertaa määrityksiäsi uuteen malliin ja ota tarkoitukselliset ohitukset uudelleen käyttöön.

## Vaihda sovellustiedostot

Asenna puhdas kopio uudesta julkaisusta. Siirrä eteenpäin sivustokohtaisia ​​tiedostoja, älä vanhoja sovellustiedostoja.

Erityisesti:

- aloita uudesta numerosta `config.inc.php-sample`;
- siirtää vaaditut arvot vanhasta `config.inc.php`;
- käytä uudelleen mukautettuja teemoja ja UKK-sisältöä tarkoituksella; ja
- älä korvaa uusia oletustiedostoja vanhoilla kopioilla.

## Tietokannan päivitys

MRBS päivittää tuetut historialliset skeemat automaattisesti, kun sovellus suoritetaan ensimmäisen kerran. Se voi pyytää tietokannan valtuustietoja, joilla on oikeus muuttaa taulukoita.

Käytä erillistä päivitystiliä, jos normaali ajonaikainen tili ei voi muuttaa skeemaa.

## Vahvistus

Testaa päivityksen jälkeen:

- kirjautuminen ja uloskirjautuminen;
- järjestelmänvalvojan käyttöoikeudet;
- päivä-, viikko- ja kuukausinäkymät;
- luoda, muokata ja poistaa;
- toistuvat varaukset;
- hyväksyntä ja rekisteröinti, jos mahdollista;
- haku, raportit ja vienti;
- sähköpostin toimitus; ja
- tausta- tai integrointipolut, kuten LDAP, SAML tai CMS-kirjautuminen.

Tarkista järjestelmänvalvojan **Ohje**-sivulta odotetut MRBS- ja malliversiot.

## Palautus

Palautus vaatii sekä aiemmat sovellustiedostot että yhteensopivan tietokannan varmuuskopion. Vain tiedostojen palauttaminen voi jättää vanhan sovelluksen liitettynä uudempaan skeemaan.