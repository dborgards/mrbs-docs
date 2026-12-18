# Sikkerhet

Sikkerhet avhenger av webserveren, PHP, databasen, MRBS-konfigurasjonen og den valgte identitetsleverandøren.

## Hold programvare oppdatert

Ved kalenderimport koder MRBS filnavn før visning for å hindre XSS.

[GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp) · [MRBS 1.13.3 versjonsnotater](../reference/release-notes.md) · [`SECURITY.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/SECURITY.md)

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

```php
$auth['log_credentials'] = false;
```

## Rutinemessig gjennomgang

Gjennomgå regelmessig:

- administratorkontoer;
- område- og romadministratorkontakter;
- offentlige rapportnøkler;
- identitetsleverandørens hemmeligheter;
- gjenoppretting av sikkerhetskopier;
- avhengighet og utgivelsesoppdateringer; og
- web- og applikasjonslogger for uventet tilgang.
