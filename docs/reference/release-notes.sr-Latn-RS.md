# MRBS 1.12.2 beleške o izdanju

MRBS 1.12.2 objavljen je 26. maja 2026. Ovaj priručnik opisuje upravo tu verziju.

## Bezbednost

Izdanje uključuje:

- sprečavanje otvorenih preusmeravanja;
- popravke za potencijalna otvorena preusmeravanja na nekoliko putanja;
- ispravka otvorenog preusmeravanja u režimu kioska, praćena kao CVE-2026-46688; i
- ispravka falsifikovanja zahteva na strani servera vezana za uvoz, praćena kao CVE-2026-46382.

## Kompatibilnost i održavanje

Značajne promene uključuju:

- PHP 8.5 ispravke kompatibilnosti;
- poboljšano otkrivanje nestalih PDO drajvera;
- preporuke za proširenja `intl` i `mbstring`;
- PHPMailer ažuriranja;
- poboljšanja lokalnog i jezičkog rukovanja; i
- ažurirani URL podaci o vremenskoj zoni.

## Funkcionalna poboljšanja

Izdanje dodaje ili poboljšava:

- iCalendar komponente;
- uvoz i izvoz prilagođenih polja;
- podrazumevane vrednosti za prilagođena polja za novi unos;
- sortiranje korisnika bez obzira na velika i mala slova;
- rukovanje politikom rezervacije za administratore; i
- ponašanje kioska u instalacijama sa više lokacija.

Za kompletnu istoriju promena, pročitajte datoteku `NEWS` isporučenu sa MRBS 1.12.2.

!!! note

    Beleške o izdanju sumiraju promene; nisu zamena za [postupak nadogradnje](../operations/upgrading.md) ili pregled lokalne konfiguracije.
