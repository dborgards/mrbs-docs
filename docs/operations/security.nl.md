# Beveiliging

De beveiliging is afhankelijk van de webserver, PHP, database, MRBS configuratie en de geselecteerde identiteitsprovider.

## Houd software actueel

MRBS 1.12.2 bevat beveiligingsoplossingen, waaronder bescherming tegen open omleidingen en vervalsing van verzoeken aan de serverzijde. Controleer latere releases en beveiligingsadviezen in plaats van 1.12.2 als permanent actueel te beschouwen.

Houd PHP, de database, de webserver en het besturingssysteem binnen de ondersteunde levenscycli van de leverancier.

## Bescherm configuratie en transport

- Serveer MRBS boven HTTPS.
- Beperk de toegang tot `config.inc.php`.
- Houd database-, SMTP, LDAP en API-referenties buiten het bronbeheer.
- Controleer TLS peers en hostnamen.
- Roteer inloggegevens na vermoedelijke blootstelling.

## Databaserechten

Gebruik een speciaal runtime-databaseaccount. Verleen alleen de rechten die de toepassing vereist. Gebruik een afzonderlijk schemawijzigingsaccount voor upgrades waar dit operationeel praktisch haalbaar is.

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
- contacten van gebieds- en kamerbeheerders;
- sleutels voor openbare rapporten;
- geheimen van identiteitsproviders;
- back-upherstel;
- afhankelijkheids- en release-updates; en
- web- en applicatielogboeken voor onverwachte toegang.