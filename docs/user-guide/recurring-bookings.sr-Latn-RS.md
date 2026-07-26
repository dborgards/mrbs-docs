# Ponavljajuće rezervacije

Ponavljajuće rezervacije kreiraju seriju iz jednog obrasca za rezervaciju. Korisni su za nedeljne sastanke tima, mesečne preglede, nastavne periode i druge redovne događaje.

## Napravite seriju

Kada je recidiv dostupan:

1. Napravite rezervaciju normalno.
2. Omogućite opciju ponavljanja.
3. Izaberite obrazac ponavljanja i interval.
4. Podesite datum završetka serije.
5. Pregledajte generisane datume i sačuvajte.

Tačni obrasci koji se nude zavise od konfigurisanog režima kalendara.

## Mesečne pozicije

MRBS pravi razliku između numerisanog radnog dana i poslednjeg radnog dana u mesecu.

- **Peti ponedeljak** stvara pojavu samo u mesecima koji sadrže pet ponedeljka.
- **Prošli ponedeljak** koristi četvrti ponedeljak kada mesec ima samo četiri.

Ista razlika važi i kada se broji unazad od kraja meseca.

## Sukobi i ograničenja

Svaka generisana pojava se proverava. Serija može propasti kada:

- jedan ili više datuma su u sukobu sa postojećom rezervacijom;
- događaj krši politiku područja;
- serija premašuje konfigurisani maksimalni broj unosa; ili
- traženi krajnji datum je izvan dozvoljenog okvira za rezervaciju.

MRBS 1.12.2 podrazumevano je maksimalno 366 generisanih unosa. Administratori mogu da promene `$max_rep_entrys`, ali bi trebalo da zadrže praktična ograničenja kako bi sprečili slučajne velike serije.

## Promenite ili izbrišite seriju

Kada uređujete ili brišete ponovljenu rezervaciju, MRBS pravi razliku između jedne pojave i serije.

Koristite promenu za jedno pojavljivanje za izuzetak kao što je premešteni sastanak. Promenite seriju kada se promeni sam raspored.

!!! warning

    Pre nego što izbrišete ili suštinski promenite dugotrajnu seriju, proverite da li su pojedinačna pojavljivanja već izmenjena. Radnja za čitav niz može uticati na više rezervacija nego što je planirano.