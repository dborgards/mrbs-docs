# Säkerhet

Systemets säkerhet beror på webbservern, PHP, databasen, MRBS-konfigurationen och den valda identitetsleverantören.

## Håll programvaran aktuell

- **1.14.2** · MRBS ignorerar den gamla, allmänt kända signeringsnyckeln och kopplar som standard sessioner med kakor till klientens IP-adress.
- **1.14.1** · MRBS blockerar omdirigeringar till andra webbplatser via manipulerade inloggningslänkar.
- **1.14.0** · Den här versionen åtgärdar XSS-brister i meddelanden vid kalenderimport och i utskriftsvyn i DataTables.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)

!!! warning

    Ta bort gamla kopior av `checklang.php` från webbkatalogen.
    [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)

[1.14.0 / 1.14.1 → 1.14.2](upgrading.md) · [Versionsinformation för MRBS 1.14.2](../reference/release-notes.md) · [`SECURITY.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/SECURITY.md)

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
{: #credentials }

```php
$auth['log_credentials'] = false;
```

Som standard maskerar MRBS användarnamn, lösenord samt nycklar för lösenordsåterställning och rapporter i felloggens GET- och POST-data.

## Rutinmässig granskning

Regelbundet granska:

- administratörskonton;
- områdes- och rumsadministratörskontakter;
- offentliga rapportnycklar;
- identitetsleverantörens hemligheter;
- återställning av backup;
- beroende och releaseuppdateringar; och
- webb- och programloggar för oväntad åtkomst.
