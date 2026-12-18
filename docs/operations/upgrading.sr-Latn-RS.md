# Nadogradnja

Nadogradnju MRBS tretirajte kao promenu i aplikacije i baze podataka.

## Pre nadogradnje

1. Pročitajte napomene o izdanju za svaku verziju koja se prelazi.
2. Napravite rezervnu kopiju baze podataka i proverite da li se može vratiti.
3. Napravite rezervne kopije `config.inc.php`, prilagođenih tema, datoteka sa čestim pitanjima na sajtu i drugih lokalnih promena.
4. Zabeležite trenutnu PHP, bazu podataka, autentifikaciju i konfiguraciju pošte.
5. Zakažite period održavanja za proizvodne sisteme.

!!! warning

    Nemojte zameniti instalaciju i pretpostaviti da će lokalne promene preživeti. Uporedite svoju konfiguraciju sa novim uzorkom i ponovo primenite namerne zamene.

## 1.12.x → 1.13.3

[MRBS 1.13.3 beleške o izdanju](../reference/release-notes.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/UPGRADE.md)

Za resetovanje lozinke uz `db` unesite u `$url_base` punu javnu URL adresu sa protokolom, imenom servera i putanjom. U suprotnom se veza skriva, a zahtevi vraćaju na prijavu.

```php
$url_base = "https://example.org/mrbs";
```

- Za `ext` i `nw` prosledite argumente sa razmacima u nizu. Tekst se deli na belinama čak i unutar navodnika.
- CSV izvoz dodaje apostrof ispred teksta koji počinje znakom `=`, `+`, `-`, `@`, `TAB`, `CR`. Brojevi se ne menjaju.
- Uklonite `$clipped`. Mesečni prikaz i dalje koristi `$clipped_month`.

[Eksterni program](../authentication/external.md) · [Pretraga i izveštaji](../user-guide/search-and-reports.md)

## Zamenite datoteke aplikacije

Instalirajte čistu kopiju novog izdanja. Prenesite datoteke specifične za lokaciju, a ne stare datoteke aplikacija.

posebno:

- počnite od novog `config.inc.php-sample`;
- preneti tražene vrednosti sa starog `config.inc.php`;
- namerno ponovo primeniti prilagođene teme i sadržaj često postavljanih pitanja; i
- ne zamenjujte nove podrazumevane datoteke starim kopijama.

## Nadogradnja baze podataka

Standardna šema ostaje na verziji 82. Ne pokrećite ponovo instalacione skripte.

MRBS automatski nadograđuje podržane istorijske šeme kada se aplikacija prvi put pokrene. Može da zahteva akreditive baze podataka sa pravima da menja tabele.

Koristite namenski nalog za nadogradnju ako uobičajeni nalog za vreme izvršavanja ne može da promeni šemu.

## Verifikacija

Proverite server i putanju u vezi za resetovanje lozinke. Istovremeno rezervišite istu salu u istom terminu iz dve sesije. Samo jedna rezervacija treba da uspe.

Nakon nadogradnje, testirajte:

- prijavljivanje i odjavljivanje;
- administratorski pristup;
- prikazi dana, nedelje i meseca;
- kreirati, uređivati i brisati;
- ponavljajuće rezervacije;
- odobrenje i registracija gde je omogućeno;
- pretraga, izveštaji i izvoz;
- isporuka putem e-pošte; i
- tokove autentifikacije ili integracije kao što su LDAP, SAML ili prijava preko CMS-a.

Proverite stranicu administratora **Pomoć** za očekivane verzije MRBS i šeme.

## Rollback

Vraćanje zahteva i prethodne datoteke aplikacije i rezervnu kopiju kompatibilne baze podataka. Vraćanje samo datoteka može ostaviti staru aplikaciju povezanu na noviju šemu.
