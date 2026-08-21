---
hide:
  - navigation
  - toc
---

# Møterom, uten papirstien

MRBS er en gratis, nettbasert applikasjon for bestilling av møterom og andre delte ressurser. Denne håndboken dekker **MRBS 1.12.2**.

<div class="grid cards" markdown>

-   :material-rocket-launch-outline:{ .lg .middle } **Installer MRBS**

    ---

    Klargjør PHP og en database, installer applikasjonen og fullfør det første oppsettet.

    [:octicons-arrow-right-24: Kom i gang](getting-started/requirements.md)

-   :material-calendar-edit:{ .lg .middle } **Bruk kalenderen**

    ---

    Finn et rom, opprett bestillinger og administrer gjentakende møter.

    [:octicons-arrow-right-24: Brukerveiledning](user-guide/calendar.md)

-   :material-shield-account-outline:{ .lg .middle } **Kjør installasjonen din**

    ---

    Konfigurer områder, rom, brukere, autentisering, e-post og bookingpolicy.

    [:octicons-arrow-right-24: Administratorveiledning](admin-guide/areas-and-rooms.md)

-   :material-server-security:{ .lg .middle } **Operer trygt**

    ---

    Planlegg oppgraderinger, sikre distribusjonen, feilsøk problemer og vedlikehold databasen.

    [:octicons-arrow-right-24: Driftsveiledning](operations/security.md)

</div>

## Velg din vei

=== "Ny installasjon"

    1. Sjekk [kravene](getting-started/requirements.md).
    2. Følg [installasjonsveiledningen](getting-started/installation.md).
    3. Fullfør [det første oppsettet](getting-started/first-setup.md).

=== "Eksisterende installasjon"

    1. Les [oppgraderingsguiden](operations/upgrading.md).
    2. Sikkerhetskopier både databasen og konfigurasjonen.
    3. Se gjennom [versjonsnotatene for 1.12.2](reference/release-notes.md).

=== "Må konfigurere noe"

    Start med [konfigurasjonsoversikt](admin-guide/configuration.md), bruk deretter [konfigurasjonsreferanse](reference/configuration.md) for å finne den relevante innstillingen.

!!! info "Utgivelsesspesifikk dokumentasjon"

    Denne håndboken beskriver MRBS 1.12.2. Innstillinger og oppførsel på utviklingsgrenen eller i eldre utgivelser kan variere.

## Hva MRBS gir

- Dag-, uke-, måned- og årskalendervisninger
- Fleksible gjentakende bestillinger
- Konfliktforebygging og konfigurerbare bookingpolicyer
- MySQL og PostgreSQL støtte
- Flere autentiseringsmetoder og tilgangsnivåer
- E-postvarsler, rapporter og kalendereksport
- Flere språk og konfigurasjon per område

MRBS er distribuert under GNU General Public License. Kildekode, nedlastinger og problemsporing er tilgjengelig fra [MRBS prosjekt på GitHub](https://github.com/meeting-room-booking-system/mrbs-code).
