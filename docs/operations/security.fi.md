# Tietoturva

Tietoturva muodostuu verkkopalvelimen, PHP:n, tietokannan, MRBS-määritysten ja valitun identiteetintarjoajan kokonaisuudesta.

## Pidä ohjelmisto ajan tasalla

- **1.14.2** · MRBS ohittaa vanhan, yleisesti tunnetun allekirjoitusavaimen ja sitoo evästeistunnot oletuksena asiakkaan IP-osoitteeseen.
- **1.14.1** · MRBS estää muokattujen kirjautumislinkkien kautta tehdyt uudelleenohjaukset muille sivustoille.
- **1.14.0** · Versio korjaa XSS-haavoittuvuuksia kalenterin tuontiviesteissä ja DataTables-tulostusnäkymässä.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)

!!! warning

    Poista tiedoston `checklang.php` vanhat kopiot verkkohakemistosta.
    [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)

[1.14.0 / 1.14.1 → 1.14.2](upgrading.md) · [MRBS 1.14.2:n julkaisutiedot](../reference/release-notes.md) · [`SECURITY.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/SECURITY.md)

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
{: #credentials }

```php
$auth['log_credentials'] = false;
```

MRBS peittää oletuksena virhelokin GET- ja POST-tiedoista käyttäjänimet, salasanat sekä salasanan palautusavaimet ja raporttiavaimet.

## Säännöllinen tarkistus

Tarkista säännöllisesti:

- järjestelmänvalvojan tilit;
- alueen ja huoneen ylläpitäjän yhteystiedot;
- julkiset raporttiavaimet;
- identiteetintarjoajan arkaluontoiset tunnistetiedot;
- varmuuskopion palauttaminen;
- riippuvuus- ja julkaisupäivitykset; ja
- verkko- ja sovelluslokit odottamattoman käytön varalta.
