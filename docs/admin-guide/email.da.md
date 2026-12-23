# E-mailnotifikationer

MRBS kan underrette administratorer, kontaktpersoner for lokaler, den der har oprettet bookingen, og andre modtagere, når en booking ændres.

## Vælg en afsendelsesmetode

MRBS 1.14.2 understøtter PHP mail, Sendmail, qmail og SMTP. SMTP er normalt den nemmeste løsning at diagnosticere og sikre.

```php
$mail_settings['admin_backend'] = 'smtp';

$smtp_settings['host'] = 'mail.example.org';
$smtp_settings['port'] = 587;
$smtp_settings['auth'] = true;
$smtp_settings['secure'] = 'tls';
$smtp_settings['username'] = 'mrbs@example.org';
$smtp_settings['password'] = 'replace-this-password';
```

SMTP med godkendelse kræver som standard TLS. Hvis `$smtp_settings['secure']` er tom, bruges STARTTLS.

Offentliggør ikke legitimationsoplysninger til e-mail.

## Konfigurer afsender og modtagere

Indstil en gyldig afsenderadresse, og beslut hvilke roller der modtager beskeder:

```php
$mail_settings['from'] = 'mrbs@example.org';
$mail_settings['recipients'] = 'facilities@example.org';

$mail_settings['admin_on_bookings'] = true;
$mail_settings['area_admin_on_bookings'] = true;
$mail_settings['room_admin_on_bookings'] = true;
$mail_settings['booker'] = true;
```

Du kan uafhængigt aktivere beskeder for nye, ændrede og slettede reservationer.

MRBS kontrollerer retten til at redigere den oprindelige reservation, før der sendes oplysninger via e-mail. Hvis ændringen rulles tilbage, slettes ventende meddelelser.

## Beskedens indhold

Beskeder kan omfatte:

- reservationsdetaljer;
- HTML-formatering; og
- en iCalendar-vedhæftet fil.

Overvej beskyttelsen af personlige oplysninger, før du medtager alle detaljer. Når e-mailen er sendt, er oplysningerne ikke længere beskyttet af applikationens adgangskontrol.

## Transportsikkerhed

Behold kontrol af modpart og værtsnavn ved SMTP over TLS:

```php
$smtp_settings['ssl_verify_peer'] = true;
$smtp_settings['ssl_verify_peer_name'] = true;
$smtp_settings['ssl_allow_self_signed'] = false;
```

Installer det korrekte CA-certifikat i stedet for at deaktivere kontrollen.

## Testmeddelelser

Opret, rediger og slet en testbooking. Kontrollér:

- afsender- og svaradresser;
- de tilsigtede modtagere i Til og Cc;
- levering til område- og lokaleadministratorer;
- gengivelse i HTML og almindelig tekst;
- iCalendar-vedhæftningen;
- mailserverens logfiler, hvis en besked ikke ankommer.

Aktiver kun `$mail_settings['debug']` midlertidigt, og sørg for, at fejlretningsoutput ikke kan afsløre legitimationsoplysninger for brugere.

[Nulstilling af adgangskode](../authentication/database.md) · `$url_base`
