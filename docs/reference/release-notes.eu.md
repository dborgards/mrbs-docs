# MRBS 1.12.2 bertsioaren oharrak

MRBS 1.12.2 2026ko maiatzaren 26an kaleratu zen. Eskuliburu hau bertsio horretarako idatzita dago.

## Segurtasuna

Bertsioak honako hauek ditu:

- birbideratze irekien prebentzioa;
- hainbat bidetan irekitako balizko birbideratzeen konponketak;
- kiosko moduko birbideratze ireki baten konponketa, CVE-2026-46688 identifikatzailearekin; eta
- inportazioarekin lotutako zerbitzariaren aldeko eskaera-faltsutzearen konponketa, CVE-2026-46382 identifikatzailearekin.

## Bateragarritasuna eta mantentze-lanak

Aldaketa nabarmenak hauek dira:

- PHP 8.5 bateragarritasun konponketak;
- falta diren PDO kontrolatzaileen detekzio hobetua;
- `intl` eta `mbstring` luzapenetarako gomendioak;
- PHPMailer eguneraketak;
- tokaleen eta hizkuntzen kudeaketako hobekuntzak; eta
- ordu-eremuaren URL-datu eguneratuak.

## Hobekuntza funtzionalak

Argitalpenak gehitzen edo hobetzen du:

- iCalendar osagaiak;
- eremu pertsonalizatuen inportazioa eta esportazioa;
- sarrera berriko eremu pertsonalizatuetarako balio lehenetsiak;
- maiuskulak eta minuskulak bereizten ez dituen erabiltzaile-ordenazioa;
- administratzaileentzako erreserba-politika kudeatzea; eta
- kioskoaren portaera gune anitzeko instalazioetan.

Aldaketen historia osoa ikusteko, irakurri `NEWS` fitxategia MRBS 1.12.2.

!!! note

    Argitalpen-oharrek aldaketak laburbiltzen dituzte; ez dira [berritze prozedura](../operations/upgrading.md) edo tokiko konfigurazioaren berrikuspenaren ordezkoak.
