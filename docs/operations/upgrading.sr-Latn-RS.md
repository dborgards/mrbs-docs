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

## 1.14.1 → 1.14.2 {#cookie-upgrade}

[MRBS 1.14.2 beleške o izdanju](../reference/release-notes.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

[Sesije sa kolačićima](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

- Ako `$auth['session_cookie']['secret']` nedostaje, prazan je ili ima staru podrazumevanu vrednost, MRBS generiše nasumični ključ za potpisivanje i čuva ga u bazi podataka. Korisnici moraju ponovo da se prijave.
- Opcija `$auth['session_cookie']['include_ip']` sada radi. Uz podrazumevanu vrednost `true` promena IP adrese zahteva novu prijavu. Izaberite `false` samo ako česte promene adrese ometaju pristup.

## 1.14.0 → 1.14.1 {#calendar-url}

**Uvoz kalendara putem URL-a**

Koristite krajnji HTTP ili HTTPS URL. Ime hosta mora da upućuje samo na javne IP adrese, a veb server mora da može direktno da pristupi hostu. MRBS ne prati preusmeravanja.

Preuzmite kalendar sa intraneta ili privatne adrese i uvezite ga kao datoteku.

## 1.13.x → 1.14.0

- Uklonite stare kopije datoteke `checklang.php` iz veb direktorijuma. Pokrenite [`check_language.php`](../admin-guide/text-and-translations.md) na probnoj kopiji. Pristup imaju samo administratori navedeni u `$auth['check_language_users']`.
- Metod [`config`](../authentication/index.md) više ne sadrži probne naloge. Definišite svoje korisnike u `$auth['user']` u datoteci `config.inc.php`.
- Prijava na [LDAP](../authentication/ldap.md) pomoću lozinke podrazumevano zahteva LDAPS ili StartTLS. Ako StartTLS ne uspe, veza se uvek odbija.
- [POP3](../authentication/external.md#pop3) sa USER/PASS podrazumevano zahteva šifrovanu vezu.
- [SMTP](../admin-guide/email.md) sa autentifikacijom podrazumevano zahteva TLS. Ako je `$smtp_settings['secure']` prazno, koristi se STARTTLS.

!!! warning

    Ostavite ove izuzetke isključene. Ako ih uključite, lozinke mogu biti vidljive na mreži.

    ```php
    $ldap_allow_insecure_auth = false;
    $pop3_allow_insecure_auth = false;
    $smtp_settings['allow_insecure_auth'] = false;
    ```

## 1.12.x → 1.13.x

Za resetovanje lozinke uz `db` unesite u `$url_base` punu javnu URL adresu sa protokolom, imenom servera i putanjom. U suprotnom se veza skriva, a zahtevi vraćaju na prijavu.

```php
$url_base = "https://example.org/mrbs";
```

- Za `ext` i `nw` prosledite argumente sa razmacima u nizu. Tekst se deli na belinama čak i unutar navodnika.
- CSV izvoz dodaje apostrof ispred teksta koji počinje znakom `=`, `+`, `-`, `@`, `TAB`, `CR`. Brojevi se ne menjaju.
- Uklonite `$clipped`. Mesečni prikaz i dalje koristi `$clipped_month`.

[Eksterni program](../authentication/external.md) · [Pretraga i izveštaji](../user-guide/search-and-reports.md)

## Zamenite datoteke aplikacije

Instalirajte sadržaj `web/` u novi direktorijum. Ako prepišete stari, mogu ostati zastarele datoteke.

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
