# Sikkerhed

Sikkerhed afhænger af webserveren, PHP, databasen, MRBS-konfigurationen og den valgte identitetsudbyder.

## Hold software opdateret

Denne version retter XSS-fejl i meddelelser ved kalenderimport og i udskriftsvisningen i DataTables.

[GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)

!!! warning

    Fjern alle gamle kopier af `checklang.php` fra webmappen.
    [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)

[1.13.x → 1.14.0](upgrading.md) · [Udgivelsesnoter til MRBS 1.14.0](../reference/release-notes.md) · [`SECURITY.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.0/SECURITY.md)

Hold PHP, databasen, webserveren og operativsystemet inden for understøttede leverandørlivscyklusser.

## Beskyt konfiguration og transport

- Gør kun MRBS tilgængelig via HTTPS.
- Begræns adgangen til `config.inc.php`.
- Hold legitimationsoplysninger til database, SMTP, LDAP og API ude af versionsstyring.
- Kontrollér TLS-modparten og værtsnavnet.
- Udskift legitimationsoplysninger ved mistanke om lækage.

## Databaserettigheder

Brug en særskilt databasekonto til den kørende applikation, og giv den kun de nødvendige rettigheder. Brug om muligt en separat konto med ret til at ændre skemaet ved opgraderinger.

Sikkerhedskopier indeholder booking- og brugerdata og kræver samme beskyttelse som produktionsdatabasen.

## Offentlig adgang

Gennemgå udlogget adfærd eksplicit:

- synlighed af bookingoplysninger;
- private reservationer;
- søgning og offentlige rapporter;
- kiosktilstand;
- kalendereksport;
- registreringsnavne.

Brug `$auth['deny_public_access']`, hvis al adgang skal kræve en session.

## Installationsfiler

Udsæt ikke testværktøjer, SQL-scripts, sikkerhedskopier, logfiler eller konfigurationskopier gennem webserveren. Filer såsom `testdata.php` er til test og må ikke forblive offentligt tilgængelige.

## Logning

Log driftsfejl uden legitimationsoplysninger eller indhold fra private bookinger. Logning af legitimationsoplysninger er som standard deaktiveret og bør forblive sådan:

```php
$auth['log_credentials'] = false;
```

## Rutinemæssig gennemgang

Gennemgå regelmæssigt:

- administratorkonti;
- kontaktpersoner for område- og lokaleadministratorer;
- nøgler til offentlige rapporter;
- identitetsudbyderens følsomme oplysninger;
- gendannelse af sikkerhedskopier;
- opdateringer til afhængigheder og udgivelser;
- web- og applikationslogfiler for uventet adgang.
