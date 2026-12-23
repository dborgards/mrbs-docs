# Sikkerhet

Sikkerhet avhenger av webserveren, PHP, databasen, MRBS-konfigurasjonen og den valgte identitetsleverandøren.

## Hold programvare oppdatert

- **1.14.2** · MRBS ignorerer den gamle, offentlig kjente signeringsnøkkelen og knytter som standard økter med informasjonskapsler til klientens IP-adresse.
- **1.14.1** · MRBS blokkerer omdirigeringer til andre nettsteder via manipulerte innloggingslenker.
- **1.14.0** · Denne versjonen retter XSS-feil i meldinger ved kalenderimport og i utskriftsvisningen i DataTables.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)

!!! warning

    Fjern gamle kopier av `checklang.php` fra webkatalogen.
    [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)

[1.14.0 / 1.14.1 → 1.14.2](upgrading.md) · [MRBS 1.14.2 versjonsnotater](../reference/release-notes.md) · [`SECURITY.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/SECURITY.md)

Hold PHP, databasen, webserveren og operativsystemet innenfor støttede leverandørlivssykluser.

## Beskytt konfigurasjon og transport

- Server MRBS over HTTPS.
- Begrens tilgang til `config.inc.php`.
- Hold database-, SMTP, LDAP og API-legitimasjon utenfor kildekontroll.
- Bekreft TLS jevnaldrende og vertsnavn.
- Roter legitimasjon etter mistenkt eksponering.

## Databaserettigheter

Bruk en dedikert applikasjonens databasekonto. Gi bare rettighetene applikasjonen krever. Bruk en egen konto for endring av skjema for oppgraderinger der det er praktisk mulig.

Sikkerhetskopier inneholder booking- og brukerdata og krever samme beskyttelse som produksjonsdatabasen.

## Offentlig tilgang

Gjennomgå avlogget atferd eksplisitt:

- bestillingsdetaljsynlighet;
- private bestillinger;
- søk og offentlige rapporter;
- kiosk-modus;
- kalender eksport; og
- registreringsnavn.

Bruk `$auth['deny_public_access']` når all tilgang skal kreve en økt.

## Installasjonsfiler

Ikke utsett testverktøy, SQL-skript, sikkerhetskopier, logger eller konfigurasjonskopier gjennom webserveren. Filer som `testdata.php` er for testing og må ikke forbli offentlig tilgjengelige.

## Logging

Logg driftsfeil uten legitimasjon eller privat bookinginnhold. Påloggingslogging er deaktivert som standard og bør forbli deaktivert:
{: #credentials }

```php
$auth['log_credentials'] = false;
```

Som standard skjuler MRBS brukernavn, passord og nøkler for tilbakestilling av passord og rapporter i GET- og POST-data i feilloggen.

## Rutinemessig gjennomgang

Gjennomgå regelmessig:

- administratorkontoer;
- område- og romadministratorkontakter;
- offentlige rapportnøkler;
- identitetsleverandørens hemmeligheter;
- gjenoppretting av sikkerhetskopier;
- avhengighet og utgivelsesoppdateringer; og
- web- og applikasjonslogger for uventet tilgang.
