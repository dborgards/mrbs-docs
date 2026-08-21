---
hide:
  - navigation
  - toc
---

# Vergaderruimtes, zonder papieren spoor

MRBS is een gratis webgebaseerde applicatie voor het boeken van vergaderruimtes en andere gedeelde bronnen. Deze handleiding behandelt **MRBS 1.12.2**.

<div class="grid cards" markdown>

-   :material-rocket-launch-outline:{ .lg .middle } **Installeren MRBS**

    ---

    Bereid PHP en een database voor, installeer de applicatie en voltooi de eerste installatie.

    [:octicons-arrow-right-24: Aan de slag](getting-started/requirements.md)

-   :material-calendar-edit:{ .lg .middle } **Gebruik de kalender**

    ---

    Vind een ruimte, maak boekingen en beheer terugkerende vergaderingen.

    [:octicons-arrow-right-24: Gebruikershandleiding](user-guide/calendar.md)

-   :material-shield-account-outline:{ .lg .middle } **Voer uw installatie uit**

    ---

    Configureer gebouwen, ruimtes, gebruikers, authenticatie, e-mail en boekingsbeleid.

    [:octicons-arrow-right-24: Handleiding voor beheerders](admin-guide/areas-and-rooms.md)

-   :material-server-security:{ .lg .middle } **Veilig werken**

    ---

    Plan upgrades, beveilig de implementatie, los problemen op en onderhoud de database.

    [:octicons-arrow-right-24: Bedieningshandleiding](operations/security.md)

</div>

## Kies jouw pad

=== "Nieuwe installatie"

    1. Controleer de [vereisten](getting-started/requirements.md).
    2. Volg de [installatiehandleiding](getting-started/installation.md).
    3. Voltooi de [eerste configuratie](getting-started/first-setup.md).

=== "Bestaande installatie"

    1. Lees de [upgrade-gids](operations/upgrading.md).
    2. Maak een back-up van zowel de database als de configuratie.
    3. Bekijk de [1.12.2 releaseopmerkingen](reference/release-notes.md).

=== "Moet iets configureren"

    Begin met [configuratieoverzicht](admin-guide/configuration.md) en gebruik vervolgens [configuratiereferentie](reference/configuration.md) om de relevante instelling te vinden.

!!! info "Releasespecifieke documentatie"

    Deze handleiding beschrijft MRBS 1.12.2. Instellingen en gedrag in de ontwikkelingstak of in oudere releases kunnen verschillen.

## Wat MRBS biedt

- Dag-, week-, maand- en jaarkalenderweergaven
- Flexibele terugkerende boekingen
- Conflictpreventie en configureerbaar boekingsbeleid
- MySQL en PostgreSQL ondersteuning
- Meerdere authenticatiemethoden en toegangsniveaus
- E-mailmeldingen, rapporten en agenda-export
- Meerdere talen en configuratie per gebouw

MRBS wordt gedistribueerd onder de GNU General Public License. Broncode, downloads en probleemtracking zijn beschikbaar via [MRBS project op GitHub](https://github.com/meeting-room-booking-system/mrbs-code).
