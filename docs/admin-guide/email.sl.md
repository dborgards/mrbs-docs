# E-poštna obvestila

Ob spremembi rezervacije lahko MRBS obvesti skrbnike, kontaktne osebe sob, avtorja rezervacije in druge prejemnike.

## Izberite način pošiljanja

MRBS 1.14.2 lahko pošilja pošto prek PHP mail, Sendmail, qmail ali SMTP. SMTP je navadno najlažje diagnosticirati in varno nastaviti.

```php
$mail_settings['admin_backend'] = 'smtp';

$smtp_settings['host'] = 'mail.example.org';
$smtp_settings['port'] = 587;
$smtp_settings['auth'] = true;
$smtp_settings['secure'] = 'tls';
$smtp_settings['username'] = 'mrbs@example.org';
$smtp_settings['password'] = 'replace-this-password';
```

SMTP s preverjanjem pristnosti privzeto zahteva TLS. Če je `$smtp_settings['secure']` prazen, se uporabi STARTTLS.

Ne objavljajte poštnih poverilnic.

## Konfigurirajte pošiljatelja in prejemnike

Nastavite veljaven naslov pošiljatelja in se odločite, katere vloge bodo prejemale sporočila:

```php
$mail_settings['from'] = 'mrbs@example.org';
$mail_settings['recipients'] = 'facilities@example.org';

$mail_settings['admin_on_bookings'] = true;
$mail_settings['area_admin_on_bookings'] = true;
$mail_settings['room_admin_on_bookings'] = true;
$mail_settings['booker'] = true;
```

Neodvisno lahko omogočite sporočila za nove, spremenjene in izbrisane rezervacije.

MRBS pred pošiljanjem podrobnosti po e-pošti preveri pravico do urejanja izvirne rezervacije. Ob razveljavitvi spremembe zavrže čakajoča obvestila.

## Vsebina sporočila

Sporočila lahko vključujejo:

- podrobnosti o rezervaciji;
- oblikovanje HTML; in
- prilogo iCalendar.

Pred vključitvijo vseh podrobnosti upoštevajte zasebnost. E-pošta zapusti mejo nadzora dostopa aplikacije.

## Varnost prometa

Omogočite preverjanje enakovrednih in gostiteljskih imen za SMTP TLS:

```php
$smtp_settings['ssl_verify_peer'] = true;
$smtp_settings['ssl_verify_peer_name'] = true;
$smtp_settings['ssl_allow_self_signed'] = false;
```

Namestite pravilnega overitelja potrdil, namesto da onemogočite preverjanje.

## Testna obvestila

Ustvarite, spremenite in izbrišite testno rezervacijo. Preverite:

- naslov pošiljatelja in naslov za odgovor;
- namenjeni prejemniki Za in Kp;
- dostava skrbnika področja in sobe;
- upodabljanje HTML in navadnega besedila;
- obnašanje priloge iCalendar; in
- poštni strežnik beleži, ko sporočilo ne prispe.

Omogočite `$mail_settings['debug']` samo začasno in zagotovite, da izhodni podatki za odpravljanje napak ne morejo razkriti poverilnic uporabnikom.

[Ponastavitev gesla](../authentication/database.md) · `$url_base`
