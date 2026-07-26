# Brugere og tilladelser

MRBS bruger tre adgangsniveauer:

| Niveau | Betydning | Typiske evner |
| --- | --- | --- |
| 0 | Ukendt bruger | Se information tilladt for offentligheden |
| 1 | Autentificeret bruger | Opret bookinger og administrer deres egne bookinger |
| 2 | Administrator | Administrer lokaler, områder, brugere og andre brugeres reservationer |

De nøjagtige tilladelser afhænger af indstillinger for godkendelse, session og bookingpolitik.

## Database brugere

Med standard `db`-godkendelsesmetoden gemmes brugere og adgangsniveauer i MRBS-databasen og administreres via brugeradministrationsgrænsefladen.

Administratorer kan oprette brugere, ændre adgangsniveauer, nulstille adgangskoder og administrere beskyttede profilfelter.

## Eksterne brugere

Med LDAP, SAML, WordPress, Joomla eller en anden ekstern udbyder administreres legitimationsoplysninger uden for MRBS. MRBS mangler stadig en måde at identificere administratorer på, normalt gennem konfiguration, eksterne grupper, roller eller attributter.

Opret ikke dublerede lokale legitimationsoplysninger, når den eksterne udbyder er kilden til sandheden.

## Område- og lokaleadministratorer

Område- og værelseskontakter kan modtage meddelelser og, afhængigt af politik, administrere reservationer for deres ressourcer. Brug disse roller til at uddelegere det daglige arbejde uden at give systemdækkende administration.

## Begræns kapaciteter

MRBS 1.12.2 indeholder indstillinger for begrænsning af:

- offentlig adgang;
- hvem kan oprette bookinger;
- gentagne reservationer, flerdages eller multirums reservationer;
- kopiering af andre brugeres reservationer;
- synlighed af andre brugere og registranter;
- registrering på vegne af en anden bruger;
- administrator undtagelser fra bookingpolitik; og
- reservationstyper forbeholdt administratorer.

Gennemgå disse kontroller sammen i stedet for at aktivere dem isoleret.

## Princippet om mindste privilegium

- Hold antallet af systemadministratorer lille.
- Brug separate administrator- og normale konti, hvor det er praktisk muligt.
- Fjern straks adgangen, når ansvar ændres.
- Beskyt nulstilling af adgangskode og e-mail-indstillinger.
- Test offentlige og godkendte visninger separat.