# Obaveštenja e-poštom

Kada se rezervacija promeni, MRBS može da obavesti administratore, kontakt osobe za sobe, autora rezervacije i druge primaoce.

## Izaberite način slanja

MRBS 1.14.2 može da šalje poštu preko PHP mail, Sendmail, qmail ili SMTP. SMTP je obično najlakše dijagnostikovati i bezbedno podesiti.

```php
$mail_settings['admin_backend'] = 'smtp';

$smtp_settings['host'] = 'mail.example.org';
$smtp_settings['port'] = 587;
$smtp_settings['auth'] = true;
$smtp_settings['secure'] = 'tls';
$smtp_settings['username'] = 'mrbs@example.org';
$smtp_settings['password'] = 'replace-this-password';
```

SMTP sa autentifikacijom podrazumevano zahteva TLS. Ako je `$smtp_settings['secure']` prazno, koristi se STARTTLS.

Ne objavljujte akreditive za poštu.

## Konfigurišite pošiljaoca i primaoce

Podesite važeću adresu pošiljaoca i odlučite koje uloge primaju poruke:

```php
$mail_settings['from'] = 'mrbs@example.org';
$mail_settings['recipients'] = 'facilities@example.org';

$mail_settings['admin_on_bookings'] = true;
$mail_settings['area_admin_on_bookings'] = true;
$mail_settings['room_admin_on_bookings'] = true;
$mail_settings['booker'] = true;
```

Možete samostalno omogućiti poruke za nove, promenjene i izbrisane rezervacije.

Pre slanja detalja e-poštom MRBS proverava pravo na izmenu prvobitne rezervacije. Ako se izmena poništi, odbacuje obaveštenja na čekanju.

## Sadržaj poruke

Poruke mogu uključivati:

- detalji rezervacije;
- HTML formatiranje; i
- iCalendar prilog.

Razmotrite privatnost pre nego što uključite sve detalje. E-pošta napušta granicu kontrole pristupa aplikacije.

## Bezbednost transporta

Neka verifikaciju ravnopravnih i host imena bude omogućeno za SMTP TLS:

```php
$smtp_settings['ssl_verify_peer'] = true;
$smtp_settings['ssl_verify_peer_name'] = true;
$smtp_settings['ssl_allow_self_signed'] = false;
```

Instalirajte ispravan autoritet sertifikata umesto da onemogućite verifikaciju.

## Test obaveštenja

Napravite, promenite i izbrišite probnu rezervaciju. Proverite:

- adrese pošiljaoca i odgovora;
- primaoci namenjeni Za i Cc;
- isporuka administratora prostora i sobe;
- HTML i prikaz običnog teksta;
- ponašanje priloga iCalendar; i
- mail-server evidentira kada poruka ne stigne.

Omogućite `$mail_settings['debug']` samo privremeno i osigurajte da izlaz za otklanjanje grešaka ne može da izloži akreditive korisnicima.

[Resetovanje lozinke](../authentication/database.md) · `$url_base`
