# Søgning og rapporter

Søgning hjælper brugere med at finde reservationer. Rapporter giver strukturerede resultater for et datointerval og kan eksporteres.

## Søg

Brug søgning, når du kender en del af en bookingtitel, beskrivelse, skaber eller andet indekseret felt. Resultaterne er pagineret; standardsidestørrelsen styres af `$search["count"]`.

Private felter og reservationsdetaljer forbliver underlagt adgangskontrol.

## Rapporter

Rapporter kan filtreres efter:

- datointerval;
- område eller værelse;
- booking type;
- skaberen;
- beskrivelse eller andre reservationsfelter; og
- tilpassede felter tilføjet til databasen.

Standardrapporteringsperioden er 60 dage i MRBS 1.12.2.

## Eksporter

Afhængigt af rapporten og installationskonfigurationen kan resultaterne downloades som CSV, regneark eller andre understøttede formater.

Kalenderposter kan også eksporteres som iCalendar-data. Dette er beregnet til udveksling med kalenderklienter og andre planlægningssystemer.

## Offentlige rapporter

Administratorer kan eksponere udvalgte rapporter uden normal godkendelse ved hjælp af rapportnøgler og tilladelseslister. Dette er deaktiveret som standard.

!!! warning

    Offentlig rapportadgang kan afsløre bookingoplysninger. Begræns tilladte områder og rum, brug nøgler, der ikke kan gættes, og bekræft resultatet, mens du er logget ud, før du udgiver et link.