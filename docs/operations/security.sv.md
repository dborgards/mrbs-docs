# Säkerhet

Systemets säkerhet beror på webbservern, PHP, databasen, MRBS-konfigurationen och den valda identitetsleverantören.

## Håll programvaran aktuell

Vid kalenderimport kodar MRBS filnamnen före visning för att förhindra XSS.

[GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp) · [Versionsinformation för MRBS 1.13.3](../reference/release-notes.md) · [`SECURITY.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/SECURITY.md)

Håll PHP, databasen, webbservern och operativsystemet inom leverantörens livscykler som stöds.

## Skydda konfiguration och transport

- Servera MRBS över HTTPS.
- Begränsa åtkomsten till `config.inc.php`.
- Håll databas, SMTP, LDAP och API-uppgifter utom källkontroll.
- Verifiera TLS kamrater och värdnamn.
- Rotera inloggningsuppgifter efter misstänkt exponering.

## Databasrättigheter

Använd ett särskilt databaskonto för programmet och ge bara de behörigheter som behövs. Använd om möjligt ett separat konto för schemaändringar vid uppgraderingar.

Säkerhetskopieringar innehåller boknings- och användardata och kräver samma skydd som produktionsdatabasen.

## Allmänhetens tillgång

Granska utloggat beteende uttryckligen:

- bokningsdetaljsynlighet;
- privata bokningar;
- sökning och offentliga rapporter;
- kioskläge;
- kalenderexport; och
- registreringsnamn.

Använd `$auth['deny_public_access']` när all åtkomst bör kräva en session.

## Installationsfiler

Exponera inte testverktyg, SQL-skript, säkerhetskopior, loggar eller konfigurationskopior via webbservern. Filer som `testdata.php` är för testning och får inte förbli offentligt tillgängliga.

## Skogsavverkning

Logga driftfel utan inloggningsuppgifter eller privat bokningsinnehåll. Autentiseringsloggning är inaktiverad som standard och bör förbli inaktiverad:

```php
$auth['log_credentials'] = false;
```

## Rutinmässig granskning

Regelbundet granska:

- administratörskonton;
- områdes- och rumsadministratörskontakter;
- offentliga rapportnycklar;
- identitetsleverantörens hemligheter;
- återställning av backup;
- beroende och releaseuppdateringar; och
- webb- och programloggar för oväntad åtkomst.
