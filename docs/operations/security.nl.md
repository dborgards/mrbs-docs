# Beveiliging

De beveiliging hangt af van de webserver, PHP, de database, de MRBS-configuratie en de gekozen identiteitsprovider.

## Houd software actueel

Bij agenda-import codeert MRBS de bestandsnamen vóór weergave om XSS te voorkomen.

[GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp) · [Releaseopmerkingen voor MRBS 1.13.3](../reference/release-notes.md) · [`SECURITY.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/SECURITY.md)

Houd PHP, de database, de webserver en het besturingssysteem binnen de ondersteunde levenscycli van de leverancier.

## Bescherm configuratie en transport

- Serveer MRBS boven HTTPS.
- Beperk de toegang tot `config.inc.php`.
- Houd database-, SMTP, LDAP en API-referenties buiten het bronbeheer.
- Controleer TLS peers en hostnamen.
- Roteer inloggegevens na vermoedelijke blootstelling.

## Databaserechten

Gebruik een speciaal databaseaccount voor de toepassing en verleen alleen de vereiste rechten. Gebruik waar dit operationeel haalbaar is een afzonderlijk account voor schemawijzigingen tijdens upgrades.

Back-ups bevatten boekings- en gebruikersgegevens en vereisen dezelfde bescherming als de productiedatabase.

## Publieke toegang

Bekijk het gedrag bij het afmelden expliciet:

- zichtbaarheid van boekingsdetails;
- privéboekingen;
- zoeken en openbare rapporten;
- kioskmodus;
- kalenderexport; en
- registratie namen.

Gebruik `$auth['deny_public_access']` wanneer voor alle toegang een sessie vereist is.

## Installatiebestanden

Stel geen testhulpprogramma's, SQL-scripts, back-ups, logboeken of configuratiekopieën via de webserver beschikbaar. Bestanden zoals `testdata.php` zijn bedoeld om te testen en mogen niet openbaar bereikbaar blijven.

## Loggen

Registreer operationele fouten zonder inloggegevens of privéboekingsinhoud. Het loggen van inloggegevens is standaard uitgeschakeld en moet uitgeschakeld blijven:

```php
$auth['log_credentials'] = false;
```

## Routinematige beoordeling

Regelmatig beoordelen:

- beheerdersaccounts;
- contacten van gebouw- en ruimtebeheerders;
- sleutels voor openbare rapporten;
- geheimen van identiteitsproviders;
- back-upherstel;
- afhankelijkheids- en release-updates; en
- web- en applicatielogboeken voor onverwachte toegang.
