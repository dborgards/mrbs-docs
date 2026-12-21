# Søk og rapporter

Søk hjelper brukere med å finne bestillinger. Rapporter gir strukturerte resultater for en datoperiode og kan eksporteres.

## Søk

Bruk søk når du kjenner en del av en bestillingstittel, beskrivelse, skaper eller annet indeksert felt. Resultatene er paginert; standard sidestørrelse kontrolleres av `$search["count"]`.

Private felt og bestillingsdetaljer forblir underlagt tilgangskontroll.

## Rapporter

Rapporter kan filtreres etter:

- datoperiode;
- område eller rom;
- bestillingstype;
- skaperen;
- beskrivelse eller andre bestillingsfelt; og
- egendefinerte felt lagt til i databasen.

Standard rapportperiode er 60 dager i MRBS 1.14.0.

## Eksporter

Avhengig av rapporten og installasjonskonfigurasjonen, kan resultatene lastes ned som CSV, regneark eller andre støttede formater.

Kalenderoppføringer kan også eksporteres som iCalendar-data. Dette er beregnet for utveksling med kalenderklienter og andre planleggingssystemer.

CSV-eksport setter en apostrof foran tekst som begynner med `=`, `+`, `-`, `@`, `TAB`, `CR`. Tall endres ikke.

```text
@team  →  '@team
-12    →  -12
```

## Offentlige rapporter

Administratorer kan eksponere utvalgte rapporter uten normal autentisering ved hjelp av rapportnøkler og godkjenningslister. Dette er deaktivert som standard.

!!! warning

    Offentlig rapporttilgang kan avsløre bestillingsinformasjon. Begrens tillatte områder og rom, bruk nøkler som er vanskelige å gjette, og kontroller resultatet mens du er logget ut før du publiserer en lenke.
