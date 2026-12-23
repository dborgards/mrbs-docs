# Beveiliging

De beveiliging hangt af van de webserver, PHP, de database, de MRBS-configuratie en de gekozen identiteitsprovider.

## Houd software actueel

- **1.14.2** · MRBS negeert de oude, algemeen bekende ondertekeningssleutel en koppelt cookiesessies standaard aan het IP-adres van de client.
- **1.14.1** · MRBS blokkeert omleidingen naar andere sites via gemanipuleerde aanmeldlinks.
- **1.14.0** · Deze versie verhelpt XSS-kwetsbaarheden in meldingen bij het importeren van agenda’s en in de afdrukweergave van DataTables.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)

!!! warning

    Verwijder oude kopieën van `checklang.php` uit de webmap.
    [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)

[1.14.0 / 1.14.1 → 1.14.2](upgrading.md) · [Releaseopmerkingen voor MRBS 1.14.2](../reference/release-notes.md) · [`SECURITY.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/SECURITY.md)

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
{: #credentials }

```php
$auth['log_credentials'] = false;
```

MRBS maskeert standaard gebruikersnamen, wachtwoorden en sleutels voor wachtwoordherstel en rapporten in de GET- en POST-gegevens van het foutenlogboek.

## Routinematige beoordeling

Regelmatig beoordelen:

- beheerdersaccounts;
- contacten van gebouw- en ruimtebeheerders;
- sleutels voor openbare rapporten;
- geheimen van identiteitsproviders;
- back-upherstel;
- afhankelijkheids- en release-updates; en
- web- en applicatielogboeken voor onverwachte toegang.
