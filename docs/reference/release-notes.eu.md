# MRBS 1.12.2 bertsioaren oharrak

MRBS 1.12.2 2026ko maiatzaren 26an kaleratu zen. Eskuliburu hau bertsio horretarako idatzita dago.

## Segurtasuna

Oharra barne hartzen du:

- birbideratze irekien prebentzioa;
- hainbat bidetan irekitako balizko birbideratzeen konponketak;
- kiosko moduan irekitako birbideratze konponketa, CVE-2026-46688 gisa jarraituta; eta
- Inportazioarekin erlazionatutako zerbitzariaren aldeko eskaera faltsutzearen konponketa, CVE-2026-46382 gisa jarraituta.

## Bateragarritasuna eta mantentze-lanak

Aldaketa nabarmenak hauek dira:

- PHP 8.5 bateragarritasun konponketak;
- falta diren PDO gidarien detekzioa hobetu;
- `intl` eta `mbstring` luzapenetarako gomendioak;
- PHPMailer eguneraketak;
- tokiko eta hizkuntza-kudeaketa hobekuntzak; eta
- ordu-eremuaren URL-datu eguneratuak.

## Hobekuntza funtzionalak

Argitalpenak gehitzen edo hobetzen du:

- iCalendar osagaiak;
- Eremu pertsonalizatuak inportatu eta esportatu;
- sarrera berriko eremu pertsonalizatuetarako balio lehenetsiak;
- Erabiltzaileak maiuskulak eta minuskulak bereizten ez dituena;
- administratzaileentzako erreserba-politika kudeatzea; eta
- kioskoaren portaera gune anitzeko instalazioetan.

Aldaketen historia osoa ikusteko, irakurri `NEWS` fitxategia MRBS 1.12.2.

!!! note

    Argitalpen-oharrek aldaketak laburbiltzen dituzte; ez dira [berritze prozedura](../operations/upgrading.md) edo tokiko konfigurazioaren berrikuspenaren ordezkoak.