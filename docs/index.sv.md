---
hide:
  - navigation
  - toc
---

# Boka mötesrum utan papper

MRBS är ett kostnadsfritt webbprogram för bokning av mötesrum och andra gemensamma resurser. Den här handboken beskriver **MRBS 1.12.2**.

<div class="grid cards" markdown>

-   :material-rocket-launch-outline:{ .lg .middle } **Installera MRBS**

    ---

    Förbered PHP och en databas, installera programmet och slutför den första installationen.

    [:octicons-arrow-right-24: Kom igång](getting-started/requirements.md)

-   :material-calendar-edit:{ .lg .middle } **Använd kalendern**

    ---

    Hitta ett rum, skapa bokningar och hantera återkommande möten.

    [:octicons-arrow-right-24: Användarhandbok](user-guide/calendar.md)

-   :material-shield-account-outline:{ .lg .middle } **Kör din installation**

    ---

    Konfigurera områden, rum, användare, autentisering, e-post och bokningspolicy.

    [:octicons-arrow-right-24: Administratörsguide](admin-guide/areas-and-rooms.md)

-   :material-server-security:{ .lg .middle } **Funktionera säkert**

    ---

    Planera uppgraderingar, säkra distributionen, felsök problem och underhåll databasen.

    [:octicons-arrow-right-24: Driftguide](operations/security.md)

</div>

## Välj din väg

=== "Ny installation"

    1. Kontrollera [kraven](getting-started/requirements.md).
    2. Följ [installationsguiden](getting-started/installation.md).
    3. Slutför den [första konfigurationen](getting-started/first-setup.md).

=== "Befintlig installation"

    1. Läs [uppgraderingsguiden](operations/upgrading.md).
    2. Säkerhetskopiera både databasen och konfigurationen.
    3. Granska [versionsinformationen för 1.12.2](reference/release-notes.md).

=== "Behöver konfigurera något"

    Börja med [konfigurationsöversikt](admin-guide/configuration.md), använd sedan [konfigurationsreferens](reference/configuration.md) för att hitta den relevanta inställningen.

!!! info "Releasespecifik dokumentation"

    Den här handboken beskriver MRBS 1.12.2. Inställningar och beteende på utvecklingsgrenen eller i äldre versioner kan skilja sig åt.

## Vad MRBS ger

- Dag-, vecka-, månads- och årskalendervyer
- Flexibla återkommande bokningar
- Konfliktförebyggande och konfigurerbara bokningspolicyer
- MySQL och PostgreSQL stöd
- Flera autentiseringsmetoder och åtkomstnivåer
- E-postmeddelanden, rapporter och kalenderexport
- Flera språk och konfiguration per område

MRBS distribueras under GNU General Public License. Källkod, nedladdningar och problemspårning är tillgängliga från [MRBS-projekt på GitHub](https://github.com/meeting-room-booking-system/mrbs-code).
