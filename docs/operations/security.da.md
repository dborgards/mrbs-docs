# Sikkerhed

Sikkerhed afhænger af webserveren, PHP, databasen, MRBS-konfigurationen og den valgte identitetsudbyder.

## Hold software opdateret

MRBS 1.12.2 indeholder sikkerhedsrettelser, herunder beskyttelse mod åbne omdirigeringer og forfalskning af anmodninger på serversiden. Overvåg senere udgivelser og sikkerhedsrådgivning i stedet for at behandle 1.12.2 som permanent aktuel.

Hold PHP, databasen, webserveren og operativsystemet inden for understøttede leverandørlivscyklusser.

## Beskyt konfiguration og transport

- Server MRBS over HTTPS.
- Begræns adgangen til `config.inc.php`.
- Hold database-, SMTP, LDAP og API-legitimationsoplysninger uden for kildekontrol.
- Bekræft TLS jævnaldrende og værtsnavne.
- Roter legitimationsoplysninger efter mistanke om eksponering.

## Database rettigheder

Brug en dedikeret runtime-databasekonto. Giv kun de privilegier, som applikationen kræver. Brug en separat konto til skemaændring til opgraderinger, hvor det er praktisk muligt.

Sikkerhedskopier indeholder booking- og brugerdata og kræver samme beskyttelse som produktionsdatabasen.

## Offentlig adgang

Gennemgå udlogget adfærd eksplicit:

- booking detaljer synlighed;
- private reservationer;
- søgning og offentlige rapporter;
- kiosk-tilstand;
- kalender eksport; og
- registreringsnavne.

Brug `$auth['deny_public_access']`, når al adgang skulle kræve en session.

## Installationsfiler

Udsæt ikke testværktøjer, SQL-scripts, sikkerhedskopier, logfiler eller konfigurationskopier gennem webserveren. Filer såsom `testdata.php` er til test og må ikke forblive offentligt tilgængelige.

## Logning

Log driftsfejl uden legitimationsoplysninger eller privat bookingindhold. Logning af legitimationsoplysninger er deaktiveret som standard og bør forblive deaktiveret:

```php
$auth['log_credentials'] = false;
```

## Rutinemæssig gennemgang

Gennemgå regelmæssigt:

- administratorkonti;
- område- og værelsesadministratorkontakter;
- offentlige rapport nøgler;
- identitetsudbyderens hemmeligheder;
- backup gendannelse;
- afhængighed og udgivelsesopdateringer; og
- web- og applikationslogfiler for uventet adgang.