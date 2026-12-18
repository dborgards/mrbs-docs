# Haku ja raportit

Haku auttaa käyttäjiä löytämään varauksia. Raportit tarjoavat jäsennellyt tulokset tietyltä ajanjaksolta, ja ne voidaan viedä.

## Etsi

Käytä hakua, kun tiedät osan varauksen otsikosta, kuvauksesta, tekijästä tai muun indeksoidun kentän sisällöstä. Tulokset jaetaan sivuille; sivun oletuskoko määritetään asetuksella `$search["count"]`.

Yksityiset kentät ja varaustiedot ovat kulunvalvonnan alaisia.

## Raportit

Raportit voidaan suodattaa seuraavilla tavoilla:

- ajanjakso;
- alue tai huone;
- varaustyyppi;
- tekijä;
- kuvaus tai muut varauskentät; ja
- tietokantaan lisätyt mukautetut kentät.

MRBS 1.13.3:ssa raportin oletusajanjakso on 60 päivää.

## Vie

Raportista ja asennuskokoonpanosta riippuen tulokset voidaan ladata CSV-tiedostona, laskentataulukkona tai muussa tuetussa muodossa.

Kalenterimerkinnät voidaan viedä myös iCalendar-muodossa. Se on tarkoitettu tietojen vaihtoon kalenterisovellusten ja muiden aikataulujärjestelmien kanssa.

CSV-vienti lisää heittomerkin tekstin eteen, jos teksti alkaa merkillä `=`, `+`, `-`, `@`, `TAB`, `CR`. Numerot eivät muutu.

```text
@team  →  '@team
-12    →  -12
```

## Julkiset raportit

Järjestelmänvalvojat voivat julkaista valittuja raportteja ilman tavallista todennusta käyttämällä raporttiavaimia ja sallittujen kohteiden luetteloita. Ominaisuus on oletusarvoisesti poissa käytöstä.

!!! warning

    Julkinen raportti voi näyttää varausten tietoja. Rajaa sallitut alueet ja huoneet, käytä vaikeasti arvattavia avaimia ja tarkista raportti uloskirjautuneena ennen linkin julkaisemista.
