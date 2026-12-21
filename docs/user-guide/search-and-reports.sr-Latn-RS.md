# Pretraga i izveštaji

Pretraga pomaže korisnicima da pronađu rezervacije, dok izveštaji daju strukturirane rezultate za izabrani period koji mogu da se izvezu.

## Traži

Koristite pretragu kada znate deo naslova rezervacije, opis, kreator ili drugo indeksirano polje. Rezultati su paginirani; podrazumevanu veličinu stranice kontroliše `$search["count"]`.

Privatna polja i detalji rezervacije ostaju pod kontrolom pristupa.

## Izveštaji

Izveštaji se mogu filtrirati prema:

- raspon datuma;
- područje ili soba;
- vrsta rezervacije;
- kreator;
- opis ili druga polja za rezervaciju; i
- prilagođena polja dodata u bazu podataka.

Podrazumevani period izveštaja je 60 dana u MRBS 1.14.0.

## Izvoz

U zavisnosti od izveštaja i konfiguracije instalacije, rezultati se mogu preuzeti kao CSV, tabela ili drugi podržani formati.

Unosi kalendara se takođe mogu izvesti kao iCalendar podaci. Ovo je namenjeno za razmenu sa klijentima kalendara i drugim sistemima za zakazivanje.

CSV izvoz dodaje apostrof ispred teksta koji počinje znakom `=`, `+`, `-`, `@`, `TAB`, `CR`. Brojevi se ne menjaju.

```text
@team  →  '@team
-12    →  -12
```

## Javni izveštaji

Administratori mogu da izlažu izabrane izveštaje bez normalne autentifikacije koristeći ključeve izveštaja i liste dozvoljenih. Ovo je podrazumevano onemogućeno.

!!! warning

    Pristup javnom izveštaju može otkriti informacije o rezervaciji. Ograničite dozvoljene oblasti i sobe, koristite ključeve koji se ne mogu pogoditi i proverite rezultat dok ste odjavljeni pre objavljivanja veze.
