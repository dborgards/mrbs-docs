# MRBS 1.14.2 beleške o izdanju

[Nadogradnja](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

## [1.14.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.2) · 2026-12-23

- [Sesije sa kolačićima](../operations/upgrading.md#cookie-upgrade) · MRBS zanemaruje stari, javno poznati ključ za potpisivanje i podrazumevano vezuje sesije sa kolačićima za IP adresu klijenta.
- Svaka sesija sa kolačićima zadržava sopstveno vreme isteka. Čuvanje sesije više ne dodaje redove u tabelu `variables`.
- [Multisite](../operations/multisite.md) · Za `site` navedite ime jednog direktorijuma. MRBS vraća HTTP 403 za `.`, `..` ili imena koja sadrže `/`, `\` ili nulti bajt.
- [`$auth['log_credentials']`](../operations/security.md#credentials) · MRBS podrazumevano u dnevniku grešaka prikriva korisnička imena, lozinke i ključeve za promenu lozinke i izveštaje u GET i POST podacima.

## [1.14.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.1) · 2026-12-23

- [Uvoz kalendara putem URL-a](../operations/upgrading.md#calendar-url) · Koristite krajnji HTTP ili HTTPS URL. Ime hosta mora da upućuje samo na javne IP adrese, a veb server mora da može direktno da pristupi hostu. MRBS ne prati preusmeravanja.
- MRBS blokira preusmeravanja na druge sajtove putem izmenjenih veza za prijavu.
- Administratori korisnika ne mogu da uređuju naloge sa višim nivoom pristupa od svog.
- Pre slanja detalja e-poštom MRBS proverava pravo na izmenu prvobitne rezervacije. Ako se izmena poništi, odbacuje obaveštenja na čekanju.
- [`$vocab_override`](../admin-guide/text-and-translations.md#calendar-messages) · Poruke pri uvozu o novim oblastima, sobama i broju događaja sada koriste MessageFormatter. ICU sintaksa za apostrofe radi i bez `intl`.

## [1.14.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.0) · 2026-12-20

- Ova verzija otklanja XSS propuste u porukama pri uvozu kalendara i u prikazu za štampu u DataTables.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)
- Metod [`config`](../authentication/index.md) više ne sadrži probne naloge. Definišite svoje korisnike u `$auth['user']` u datoteci `config.inc.php`.
  [GHSA-jvcm-rprf-v8w7](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-jvcm-rprf-v8w7)
- Prijava na [LDAP](../authentication/ldap.md) pomoću lozinke podrazumevano zahteva LDAPS ili StartTLS. Ako StartTLS ne uspe, veza se uvek odbija.
  [GHSA-hrcp-5jwx-32hx](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-hrcp-5jwx-32hx) · [GHSA-xggv-4m88-cf5m](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-xggv-4m88-cf5m)
- [POP3](../authentication/external.md#pop3) sa USER/PASS podrazumevano zahteva šifrovanu vezu.
  [GHSA-956r-34r9-jw6q](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-956r-34r9-jw6q) · [GHSA-42hc-9jg8-4w97](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42hc-9jg8-4w97)
- [SMTP](../admin-guide/email.md) sa autentifikacijom podrazumevano zahteva TLS. Ako je `$smtp_settings['secure']` prazno, koristi se STARTTLS.
  [GHSA-4f28-36q2-hxv8](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-4f28-36q2-hxv8)
- Uklonite stare kopije datoteke `checklang.php` iz veb direktorijuma. Pokrenite [`check_language.php`](../admin-guide/text-and-translations.md) na probnoj kopiji. Pristup imaju samo administratori navedeni u `$auth['check_language_users']`.
  [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)
- Docker · `MRBS_CHECK_LANGUAGE_USERS` → `$auth['check_language_users']`
- Poruke o ograničenjima rezervacija, broju prijavljenih i ponovnom postavljanju lozinke sada koriste MessageFormatter. Stari obrasci `sprintf` u `$vocab_override` i dalje rade, ali za imenovane vrednosti prikazuju upozorenje o zastareloj sintaksi.
- Sačuvajte `$db_login` i `$db_password` u datoteci izvan osnovnog direktorijuma veb lokacije. Uključite je u [`config.inc.php`](../admin-guide/config-file.md) pomoću apsolutne putanje.
- Guzzle 7.19.1 · Promises 2.6.2 · PSR-7 2.13.8

## [1.13.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.3) · 2026-12-12

- Pri uvozu kalendara MRBS kodira nazive datoteka pre prikaza radi zaštite od XSS napada. [GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp)
- Transakcija u bazi sprečava da istovremeni zahtevi dvaput rezervišu istu salu u istom terminu.
- Kada se promeni tip rezervacije, obrazac ponovo proverava maksimalno trajanje. Zasebno podesite izuzetke za sate i periode.
- Uz PostgreSQL ponovo možete preimenovati salu. Poruke o greškama oblasti pravilno prikazuju posebne znakove. [#4097](https://github.com/meeting-room-booking-system/mrbs-code/issues/4097)
- PHPMailer 7.5.0 · DataTables 3.1.6 · Buttons 4.1.4

## [1.13.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.2) · 2026-11-28

- NetWare (`nw`) · [GHSA-r36v-wm3p-29q6](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r36v-wm3p-29q6)
- POP3 · [GHSA-r4hh-fv49-vh6c](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r4hh-fv49-vh6c)
- Za `ext` i `nw` prosledite argumente sa razmacima u nizu. Tekst se deli na belinama čak i unutar navodnika.
- Uklonite `$clipped`. Mesečni prikaz i dalje koristi `$clipped_month`.

## [1.13.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.1) · 2026-11-21

- MessageFormatter · [Sačuvajte markere zamene](../admin-guide/text-and-translations.md)
- [`$auth['session_php']['use_internal_php_handler']`](../admin-guide/config-file.md)

## [1.13.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.0) · 2026-11-12

- Za resetovanje lozinke uz `db` unesite u `$url_base` punu javnu URL adresu sa protokolom, imenom servera i putanjom. U suprotnom se veza skriva, a zahtevi vraćaju na prijavu. [GHSA-73cv-hx7f-9v27](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-73cv-hx7f-9v27)
- CSV izvoz dodaje apostrof ispred teksta koji počinje znakom `=`, `+`, `-`, `@`, `TAB`, `CR`. Brojevi se ne menjaju. [GHSA-9rvp-v4ff-wpwr](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-9rvp-v4ff-wpwr)
- Samo administratori rezervacija mogu tražiti dodatne informacije. Korisnici mogu slati podsetnike samo za svoje rezervacije. [GHSA-rgxh-mqpj-353h](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rgxh-mqpj-353h)
- LDAP · `ldap_escape()` · [GHSA-r543-f38c-cq6v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r543-f38c-cq6v)

## [1.12.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.12.3) · 2026-11-07

- `ext` · [GHSA-m25x-gcj8-36f9](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-m25x-gcj8-36f9)
- XSS · [GHSA-5wqw-q7gh-j65v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-5wqw-q7gh-j65v)
- [`$auth['db']['unique_email']`](../authentication/database.md)
- [`$auth['session_php']['user_refresh_interval']`](../admin-guide/config-file.md)
