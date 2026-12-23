# E-mailmeldingen

MRBS kan beheerders, ruimtecontacten, makers van boekingen en andere ontvangers op de hoogte stellen wanneer boekingen veranderen.

## Kies een verzendmethode

MRBS 1.14.2 ondersteunt PHP mail, Sendmail, qmail en SMTP. SMTP is doorgaans de eenvoudigste optie om problemen mee vast te stellen en de verbinding te beveiligen.

```php
$mail_settings['admin_backend'] = 'smtp';

$smtp_settings['host'] = 'mail.example.org';
$smtp_settings['port'] = 587;
$smtp_settings['auth'] = true;
$smtp_settings['secure'] = 'tls';
$smtp_settings['username'] = 'mrbs@example.org';
$smtp_settings['password'] = 'replace-this-password';
```

SMTP met authenticatie vereist standaard TLS. Als `$smtp_settings['secure']` leeg is, wordt STARTTLS gebruikt.

Publiceer geen e-mailreferenties.

## Configureer afzender en ontvangers

Stel een geldig afzenderadres in en bepaal welke rollen berichten ontvangen:

```php
$mail_settings['from'] = 'mrbs@example.org';
$mail_settings['recipients'] = 'facilities@example.org';

$mail_settings['admin_on_bookings'] = true;
$mail_settings['area_admin_on_bookings'] = true;
$mail_settings['room_admin_on_bookings'] = true;
$mail_settings['booker'] = true;
```

U kunt zelfstandig berichten inschakelen voor nieuwe, gewijzigde en verwijderde boekingen.

MRBS controleert het recht om de oorspronkelijke reservering te bewerken voordat het details per e-mail verstuurt. Bij het terugdraaien van een wijziging vervallen de meldingen in de wachtrij.

## Inhoud bericht

Berichten kunnen het volgende bevatten:

- boekingsgegevens;
- HTML-opmaak; En
- een iCalendar-bijlage.

Denk aan privacy voordat u volledige details vermeldt. E-mail verlaat de toegangscontrolegrens van de applicatie.

## Transportbeveiliging

Houd peer- en hostnaamverificatie ingeschakeld voor SMTP TLS:

```php
$smtp_settings['ssl_verify_peer'] = true;
$smtp_settings['ssl_verify_peer_name'] = true;
$smtp_settings['ssl_allow_self_signed'] = false;
```

Installeer de juiste certificeringsinstantie in plaats van verificatie uit te schakelen.

## Testmeldingen

Een proefboeking maken, wijzigen en verwijderen. Rekening:

- afzender- en antwoordadressen;
- bedoeld aan en CC-ontvangers;
- levering van gebouw- en ruimtebeheerders;
- HTML en weergave van platte tekst;
- iCalendar-bijlagegedrag; En
- mail-server logt wanneer een bericht niet aankomt.

Schakel `$mail_settings['debug']` alleen tijdelijk in en zorg ervoor dat de foutopsporingsuitvoer de inloggegevens niet aan gebruikers kan onthullen.

[Wachtwoord opnieuw instellen](../authentication/database.md) · `$url_base`
