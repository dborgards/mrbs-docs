# E-mail notifikationer

MRBS kan underrette administratorer, værelseskontakter, bookingskabere og andre modtagere, når reservationer ændres.

## Vælg en backend

MRBS 1.12.2 understøtter PHP mail, Sendmail, qmail og SMTP backends. SMTP er normalt den nemmeste mulighed at diagnosticere og sikre.

```php
$mail_settings['admin_backend'] = 'smtp';

$smtp_settings['host'] = 'mail.example.org';
$smtp_settings['port'] = 587;
$smtp_settings['auth'] = true;
$smtp_settings['secure'] = 'tls';
$smtp_settings['username'] = 'mrbs@example.org';
$smtp_settings['password'] = 'replace-this-password';
```

Udgiv ikke e-mail-legitimationsoplysninger.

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

## Beskedens indhold

Beskeder kan omfatte:

- reservationsdetaljer;
- HTML-formatering; og
- en iCalendar-vedhæftet fil.

Overvej privatlivets fred, før du inkluderer alle detaljer. E-mail forlader applikationens adgangskontrolgrænse.

## Transportsikkerhed

Hold peer- og værtsnavnsbekræftelse aktiveret for SMTP TLS:

```php
$smtp_settings['ssl_verify_peer'] = true;
$smtp_settings['ssl_verify_peer_name'] = true;
$smtp_settings['ssl_allow_self_signed'] = false;
```

Installer den korrekte certifikatmyndighed i stedet for at deaktivere verifikation.

## Testmeddelelser

Opret, rediger og slet en testbooking. Tjek:

- afsender- og svaradresser;
- tiltænkte til og Cc-modtagere;
- levering af område- og værelsesadministrator;
- HTML og almindelig tekstgengivelse;
- iCalendar-vedhæftningsadfærd; og
- mail-server logger, når en besked ikke ankommer.

Aktiver kun `$mail_settings['debug']` midlertidigt, og sørg for, at fejlretningsoutput ikke kan afsløre legitimationsoplysninger for brugere.