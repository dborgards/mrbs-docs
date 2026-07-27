---
hide:
  - navigation
  - toc
---

# Lokalebooking uden papirarbejde

MRBS er en gratis, webbaseret applikation til booking af mødelokaler og andre delte ressourcer. Denne manual dækker **MRBS 1.12.2**.

<div class="grid cards" markdown>

-   :material-rocket-launch-outline:{ .lg .middle } **Installer MRBS**

    ---

    Forbered PHP og en database, installer programmet, og fuldfør den indledende opsætning.

    [:octicons-arrow-right-24: Kom godt i gang](getting-started/requirements.md)

-   :material-calendar-edit:{ .lg .middle } **Brug kalenderen**

    ---

    Find et lokale, opret reservationer, og administrer tilbagevendende møder.

    [:octicons-arrow-right-24: Brugervejledning](user-guide/calendar.md)

-   :material-shield-account-outline:{ .lg .middle } **Administrer installationen**

    ---

    Konfigurer områder, lokaler, brugere, autentificering, e-mail og bookingregler.

    [:octicons-arrow-right-24: Administratorvejledning](admin-guide/areas-and-rooms.md)

-   :material-server-security:{ .lg .middle } **Sikker drift**

    ---

    Planlæg opgraderinger, beskyt installationen, løs problemer, og vedligehold databasen.

    [:octicons-arrow-right-24: Driftsvejledning](operations/security.md)

</div>

## Vælg din vej

=== "Ny installation"

    1. Tjek [krav](getting-started/requirements.md).
    2. Følg [installationsvejledningen](getting-started/installation.md).
    3. Gennemfør [første opsætning](getting-started/first-setup.md).

=== "Eksisterende installation"

    1. Læs [opgraderingsvejledning](operations/upgrading.md).
    2. Sikkerhedskopier både databasen og konfigurationen.
    3. Gennemgå [udgivelsesnoterne til 1.12.2](reference/release-notes.md).

=== "Jeg skal konfigurere noget"

    Start med [konfigurationsoversigt](admin-guide/configuration.md), og brug derefter [konfigurationsreference](reference/configuration.md) for at finde den relevante indstilling.

!!! info "Udgivelsesspecifik dokumentation"

    Denne manual beskriver MRBS 1.12.2. Indstillinger og adfærd på udviklingsgrenen eller i ældre udgivelser kan variere.

## Hvad MRBS giver

- Dag-, uge-, måneds- og årskalendervisninger
- Fleksible tilbagevendende bookinger
- Konfliktforebyggelse og konfigurerbare bookingregler
- Understøttelse af MySQL og PostgreSQL
- Flere autentificeringsmetoder og adgangsniveauer
- E-mail-meddelelser, rapporter og kalendereksport
- Flere sprog og konfiguration pr. område

MRBS distribueres under GNU General Public License. Kildekode, downloads og fejlsporing findes i [MRBS-projektet på GitHub](https://github.com/meeting-room-booking-system/mrbs-code).
