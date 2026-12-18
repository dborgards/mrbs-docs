# Iskanje in poročila

Iskanje pomaga uporabnikom najti rezervacije, poročila pa ponujajo strukturirane rezultate za izbrano obdobje, ki jih je mogoče izvoziti.

## Iskanje

Uporabite iskanje, ko poznate del naslova rezervacije, opisa, ustvarjalca ali drugega indeksiranega polja. Rezultati so ostranjeni; privzeto velikost strani nadzira `$search["count"]`.

Zasebna polja in podrobnosti o rezervaciji ostajajo predmet nadzora dostopa.

## Poročila

Poročila je mogoče filtrirati po:

- časovno obdobje;
- področje ali soba;
- vrsta rezervacije;
- ustvarjalec;
- opis ali druga polja za rezervacijo; in
- polja po meri dodana v bazo podatkov.

Privzeto obdobje poročila je 60 dni v MRBS 1.13.3.

## Izvozi

Odvisno od poročila in konfiguracije namestitve je mogoče rezultate prenesti kot CSV, preglednico ali druge podprte oblike zapisa.

Koledarske vnose je mogoče izvoziti tudi kot podatke iCalendar. To je namenjeno izmenjavi z odjemalci koledarja in drugimi sistemi za načrtovanje.

Izvoz CSV pred besedilo, ki se začne z znakom `=`, `+`, `-`, `@`, `TAB`, `CR`, doda opuščaj. Števila se ne spremenijo.

```text
@team  →  '@team
-12    →  -12
```

## Javna poročila

Skrbniki lahko izpostavijo izbrana poročila brez običajne avtentikacije z uporabo ključev poročil in seznamov dovoljenih. To je privzeto onemogočeno.

!!! warning

    Dostop do javnega poročila lahko razkrije podatke o rezervaciji. Omejite dovoljena področja in sobe, uporabite ključe, ki jih ni mogoče uganiti, in preverite rezultat, ko ste odjavljeni, preden objavite povezavo.
