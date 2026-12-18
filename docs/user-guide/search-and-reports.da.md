# Søgning og rapporter

Søgning hjælper brugere med at finde reservationer. Rapporter giver strukturerede resultater for et datointerval og kan eksporteres.

## Søg

Brug søgning, når du kender en del af bookingens titel, beskrivelse, opretter eller et andet indekseret felt. Resultaterne er opdelt i sider; standardstørrelsen styres af `$search["count"]`.

Private felter og reservationsdetaljer forbliver underlagt adgangskontrol.

## Rapporter

Rapporter kan filtreres efter:

- datointerval;
- område eller lokale;
- bookingtype;
- opretter;
- beskrivelse eller andre reservationsfelter; og
- tilpassede felter tilføjet til databasen.

Standardrapporteringsperioden er 60 dage i MRBS 1.13.3.

## Eksporter

Afhængigt af rapporten og installationens konfiguration kan resultaterne downloades som CSV, et regneark eller et andet understøttet format.

Kalenderposter kan også eksporteres som iCalendar-data. Dette er beregnet til udveksling med kalenderklienter og andre planlægningssystemer.

CSV-eksport sætter en apostrof foran tekst, der starter med `=`, `+`, `-`, `@`, `TAB`, `CR`. Tal ændres ikke.

```text
@team  →  '@team
-12    →  -12
```

## Offentlige rapporter

Administratorer kan gøre udvalgte rapporter tilgængelige uden almindelig autentificering ved hjælp af rapportnøgler og tilladelseslister. Funktionen er som standard deaktiveret.

!!! warning

    Offentlig adgang til rapporter kan afsløre bookingoplysninger. Begræns de tilladte områder og lokaler, brug nøgler, der er svære at gætte, og kontrollér resultatet uden at være logget ind, før du offentliggør et link.
