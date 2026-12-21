# Oblasti i prostorije

Oblasti i sobe čine osnovnu strukturu svake MRBS instalacije.

## Planirajte hijerarhiju

Koristite oblast za resurse koji dele ponašanje planiranja. Dobre granice područja uključuju:

- zgrada ili kampus;
- vremenska zona;
- odeljenje sa sopstvenim administratorima;
- raspored ili vremenska rezolucija; ili
- zajedničku politiku rezervacije i privatnosti.

Koristite sobe za pojedinačne resurse koje ljudi rezervišu.

## Podešavanja oblasti

Administracija područja kontroliše podešavanja kao što su:

- vremenska zona;
- planiranje na osnovu vremena ili perioda;
- vreme otvaranja i zatvaranja;
- rezolucija vremenskog slota i podrazumevano trajanje;
- rokovi za unapred rezervacije i otkazivanje;
- maksimalno trajanje rezervacije i ograničenja korišćenja;
- privatnost;
- odobrenje, podsetnici i potvrde;
- registracija; i
- podrazumevani tip rezervacije.

Podešavanja sačuvana za postojeću oblast se čuvaju u bazi podataka.

!!! important

    `areadefaults.inc.php` snabdeva podrazumevane vrednosti za **nove** oblasti. Promena ne ažurira postojeće oblasti. Uredite postojeće oblasti preko **Sobe**.

## Podešavanja prostorije

Dajte svakoj sobi jedinstveno, prepoznatljivo ime. Opisi mogu da uključuju kapacitet, opremu, pristupačnost ili uputstva za lokaciju.

Polja za kontakt administratora mogu se koristiti za obaveštenja i delegirano upravljanje. Održavajte adrese ažurne, posebno kada administratori oblasti ili prostorija primaju poruke o rezervacijama.

## Režim perioda

Režim perioda zamenjuje vreme na satu imenovanim terminima, kao što su lekcije ili smene. Definišite periode u konfiguraciji pre nego što kreirate ili promenite oblast koja ih koristi.

Promene u rasporedu uživo mogu uticati na to kako se prikazuju postojeće rezervacije. Planirajte i testirajte značajne promene perioda pre nego što ih primenite u proizvodnji.

## Prilagođena polja prostorije

MRBS može prikazati dodatne kolone baze podataka u sobama. Prilagođena polja zahtevaju promenu šeme i konfiguraciju za oznake ili opcije izbora.

Prvo napravite rezervnu kopiju baze podataka i pratite pravila prilagođenog polja u originalnom dokumentu [`INSTALL.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.0/INSTALL.md) za MRBS 1.14.0.
