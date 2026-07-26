# MRBS 1.12.2 julkaisutiedot

MRBS 1.12.2 julkaistiin 26. toukokuuta 2026. Tämä käsikirja on kirjoitettu kyseiselle julkaisulle.

## Turvallisuus

Julkaisu sisältää:

- avointen uudelleenohjausten estäminen;
- korjauksia mahdollisille avoimille uudelleenohjauksille useissa poluissa;
- kioskitilan avoimen uudelleenohjauksen korjaus, jäljitetty nimellä CVE-2026-46688; ja
- tuontiin liittyvä palvelinpuolen pyyntöväärennöskorjaus, jäljitetty nimellä CVE-2026-46382.

## Yhteensopivuus ja huolto

Huomattavia muutoksia ovat mm.

- PHP 8.5-yhteensopivuuskorjaukset;
- parannettu puuttuvien PDO-ajurien havaitseminen;
- suositukset laajennuksille `intl` ja `mbstring`;
- PHPMailer päivitykset;
- alue- ja kielenkäsittelyn parannukset; ja
- päivitetyt aikavyöhykkeen URL-tiedot.

## Toiminnallisia parannuksia

Julkaisu lisää tai parantaa:

- iCalendar komponentit;
- räätälöityjen peltojen tuonti ja vienti;
- oletusarvot uusille mukautetuille kentille;
- kirjainkoolla välitön käyttäjien lajittelu;
- varauskäytäntöjen käsittely järjestelmänvalvojille; ja
- kioskien käyttäytyminen usean sivuston asennuksissa.

Täydellisen muutoshistorian saat lukemalla `NEWS`-tiedoston, jonka mukana toimitetaan MRBS 1.12.2.

!!! note

    Julkaisutiedot sisältävät yhteenvedon muutoksista; ne eivät korvaa numeroa [päivitysmenettely](../operations/upgrading.md) tai paikallisen kokoonpanon tarkistusta.