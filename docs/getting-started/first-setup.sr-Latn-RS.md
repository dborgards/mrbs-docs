# Prvo podešavanje

Obavite ove korake pre nego što otvorite MRBS redovnim korisnicima.

## Kreirajte prvog administratora

Podrazumevani metod autentifikacije je `db`. Pri novoj instalaciji MRBS traži od vas da kreirate prvi administratorski nalog.

Koristite jedinstveni nalog sa jakom lozinkom. Napravite zasebne ne-administratorske naloge za normalne rezervacije umesto da koristite administratorski nalog za svakodnevni rad.

Ako ste izabrali drugu pozadinu za autentifikaciju, definišite njeno administratorsko mapiranje pre nego što nastavite. Pogledajte [Autentifikacija](../authentication/index.md).

## Napravite oblast

**oblast** grupiše sobe koje dele lokaciju, red vožnje ili politiku rezervacije. Primeri uključuju zgradu, kancelariju, kampus ili kolekciju opreme.

1. Prijavite se kao administrator.
2. Otvorite **Prostorije**.
3. Dodajte oblast.
4. Podesite njegovu vremensku zonu, radno vreme, vremensku rezoluciju i politiku rezervacije.
5. Sačuvajte oblast.

Podešavanja oblasti sačuvana u bazi podataka primenjuju se na tu oblast. Promene u `areadefaults.inc.php` ili ekvivalentne zamene utiču samo na oblasti kreirane kasnije.

## Napravite prostoriju

Svaki resurs koji se može rezervisati je predstavljen kao soba.

1. Otvorite oblast od **Sobe**.
2. Dodajte sobu.
3. Dajte mu jasan naziv i opis.
4. Dodajte kontakt detalje ili adresu administratora ako je potrebno.
5. Sačuvajte prostoriju.

Sobe mogu predstavljati više od fizičkih prostorija za sastanke—na primer vozila, oprema, stolovi ili prostori za učenje.

## Napravite probnu rezervaciju

Otvorite prikaz kalendara, izaberite raspoloživi termin i napravite kratku probnu rezervaciju. Potvrdite da:

- rezervacija se pojavljuje u očekivanoj sobi i vremenskoj zoni;
- druga rezervacija koja se preklapa je odbijena;
- kreator može da izmeni ili izbriše rezervaciju;
- administrator može njime upravljati; i
- konfigurisani primaoci e-pošte primaju poruku.

Izbrišite probnu rezervaciju kada se verifikacija završi.

## Pregledajte instalaciju

Kao administrator, otvorite **Help** i potvrdite:

- MRBS izveštava verzija 1.12.2;
- povezan je očekivani sistem baze podataka;
- predviđene metode autentifikacije i sesije su aktivne;
- vreme servera i vremenska zona sobe su tačni; i
- potrebno PHP ekstenzije su učitane.

Zatim pregledajte:

- [Bezbednost](../operations/security.md)
- [Korisnici i dozvole](../admin-guide/users-and-permissions.md)
- [Politika rezervacije](../admin-guide/booking-policies.md)
- [Obaveštenja e-poštom](../admin-guide/email.md)