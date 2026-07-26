# Turvallisuus

Suojaus riippuu verkkopalvelimesta, PHP, tietokannasta, MRBS kokoonpanosta ja valitusta identiteetin tarjoajasta.

## Pidä ohjelmisto ajan tasalla

MRBS 1.12.2 sisältää tietoturvakorjauksia, mukaan lukien suojaukset avoimia uudelleenohjauksia ja palvelinpuolen pyyntöjä vastaan. Tarkkaile myöhempiä julkaisuja ja tietoturvaohjeita sen sijaan, että käsittelet versiota 1.12.2 pysyvästi ajan tasalla.

Pidä PHP, tietokanta, verkkopalvelin ja käyttöjärjestelmä tuettujen toimittajan elinkaaren sisällä.

## Suojaa kokoonpano ja kuljetus

- Tarjoile MRBS numerolla HTTPS.
- Rajoita pääsy numeroon `config.inc.php`.
- Pidä tietokanta, SMTP, LDAP ja API-tunnistetiedot poissa lähteen hallinnasta.
- Vahvista TLS-kumppanit ja isäntänimet.
- Kierrä valtuustietoja epäillyn altistumisen jälkeen.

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

## Rutiiniarvostelu

Tarkista säännöllisesti:

- järjestelmänvalvojan tilit;
- alueen ja huoneen ylläpitäjän yhteystiedot;
- julkiset raporttiavaimet;
- henkilöllisyyden tarjoajan salaisuudet;
- varmuuskopion palauttaminen;
- riippuvuus- ja julkaisupäivitykset; ja
- verkko- ja sovelluslokit odottamattomia käyttöjä varten.