# Tietoturva

Tietoturva muodostuu verkkopalvelimen, PHP:n, tietokannan, MRBS-määritysten ja valitun identiteetintarjoajan kokonaisuudesta.

## Pidä ohjelmisto ajan tasalla

MRBS 1.12.2 sisältää tietoturvakorjauksia, kuten suojauksia avoimia uudelleenohjauksia ja palvelinpuolen pyyntöväärennöksiä vastaan. Seuraa uusia julkaisuja ja tietoturvatiedotteita; versio 1.12.2 ei pysy ajan tasalla loputtomasti.

Pidä PHP, tietokanta, verkkopalvelin ja käyttöjärjestelmä valmistajiensa tuetun elinkaaren piirissä.

## Suojaa kokoonpano ja kuljetus

- Käytä MRBS:ää HTTPS-yhteydellä.
- Rajoita tiedoston `config.inc.php` käyttöoikeuksia.
- Älä tallenna tietokannan, SMTP:n, LDAPin tai APIen tunnistetietoja versionhallintaan.
- Tarkista TLS-varmenteet ja palvelinten nimet.
- Vaihda tunnistetiedot, jos epäilet niiden paljastuneen.

## Tietokannan käyttöoikeudet

Käytä erillistä ajonaikaista tietokantatiliä. Myönnä vain sovelluksen edellyttämät oikeudet. Käytä erillistä skeemaa muuttavaa tiliä päivityksiin, jos se on käytännöllistä.

Varmuuskopiot sisältävät varaus- ja käyttäjätietoja ja vaativat saman suojauksen kuin tuotantotietokanta.

## Julkinen pääsy

Tarkista uloskirjautuneen käyttäjän käyttäytyminen erikseen:

- varaustietojen näkyvyys;
- yksityiset varaukset;
- etsintä ja julkiset raportit;
- kioskitila;
- kalenterin vienti; ja
- rekisteröintinimet.

Käytä `$auth['deny_public_access']`, kun kaikki käyttöoikeudet edellyttävät istuntoa.

## Asennustiedostot

Älä paljasta testiapuohjelmia, SQL-skriptejä, varmuuskopioita, lokeja tai määrityskopioita verkkopalvelimen kautta. Tiedostot, kuten `testdata.php`, ovat testausta varten, eivätkä ne saa olla julkisesti tavoitettavissa.

## Kirjaaminen

Kirjaa toimintavirheet lokiin ilman tunnistetietoja tai yksityistä varaussisältöä. Tunnistetietojen kirjaaminen on oletuksena poistettu käytöstä, ja sen pitäisi pysyä poissa käytöstä:

```php
$auth['log_credentials'] = false;
```

## Säännöllinen tarkistus

Tarkista säännöllisesti:

- järjestelmänvalvojan tilit;
- alueen ja huoneen ylläpitäjän yhteystiedot;
- julkiset raporttiavaimet;
- identiteetintarjoajan arkaluontoiset tunnistetiedot;
- varmuuskopion palauttaminen;
- riippuvuus- ja julkaisupäivitykset; ja
- verkko- ja sovelluslokit odottamattoman käytön varalta.
