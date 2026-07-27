# MRBS 1.12.2:n julkaisutiedot

MRBS 1.12.2 julkaistiin 26. toukokuuta 2026. Tämä käsikirja on kirjoitettu kyseiselle julkaisulle.

## Turvallisuus

Julkaisu sisältää:

- avointen uudelleenohjausten eston;
- korjauksia mahdollisille avoimille uudelleenohjauksille useissa poluissa;
- kioskitilan avoimen uudelleenohjauksen korjaus, jäljitetty nimellä CVE-2026-46688; ja
- tuontiin liittyvä palvelinpuolen pyyntöväärennöskorjaus, jäljitetty nimellä CVE-2026-46382.

## Yhteensopivuus ja huolto

Huomattavia muutoksia ovat mm.

- PHP 8.5-yhteensopivuuskorjaukset;
- parannettu puuttuvien PDO-ajurien havaitseminen;
- suositukset laajennuksille `intl` ja `mbstring`;
- PHPMailer-päivityksiä;
- alue- ja kielenkäsittelyn parannukset; ja
- päivitetyt aikavyöhykkeen URL-tiedot.

## Toiminnallisia parannuksia

Julkaisu lisää tai parantaa:

- iCalendar-komponentteja;
- mukautettujen kenttien tuonnin ja viennin;
- oletusarvot uusille mukautetuille kentille;
- kirjainkoosta riippumattoman käyttäjien lajittelun;
- varauskäytäntöjen käsittely järjestelmänvalvojille; ja
- kioskien käyttäytyminen usean sivuston asennuksissa.

Täydellisen muutoshistorian saat lukemalla `NEWS`-tiedoston, jonka mukana toimitetaan MRBS 1.12.2.

!!! note

    Julkaisutiedot ovat muutosten yhteenveto. Ne eivät korvaa [päivitysohjeita](../operations/upgrading.md) eivätkä paikallisten määritysten tarkistamista.
