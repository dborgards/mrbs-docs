---
hide:
  - navigation
  - toc
---

# Zasedací místnosti bez papírové stopy

MRBS je bezplatná webová aplikace pro rezervaci zasedacích místností a dalších sdílených zdrojů. Tato příručka se vztahuje na **MRBS 1.12.2**.

<div class="grid cards" markdown>

-   :material-rocket-launch-outline:{ .lg .middle } **Instalovat MRBS**

    ---

    Připravte si PHP a databázi, nainstalujte aplikaci a dokončete počáteční nastavení.

    [:octicons-arrow-right-24: Začněte](getting-started/requirements.md)

-   :material-calendar-edit:{ .lg .middle } **Použijte kalendář**

    ---

    Najděte místnost, vytvořte rezervace a spravujte opakující se schůzky.

    [:octicons-arrow-right-24: Uživatelská příručka](user-guide/calendar.md)

-   :material-shield-account-outline:{ .lg .middle } **Spusťte instalaci**

    ---

    Nakonfigurujte oblasti, místnosti, uživatele, ověřování, e-mail a zásady rezervace.

    [:octicons-arrow-right-24: Příručka správce](admin-guide/areas-and-rooms.md)

-   :material-server-security:{ .lg .middle } **Ovládejte bezpečně**

    ---

    Plánujte upgrady, zabezpečte nasazení, řešte problémy a udržujte databázi.

    [:octicons-arrow-right-24: Provozní příručka](operations/security.md)

</div>

## Vyberte si svou cestu

=== "Nová instalace"

    1. Zkontrolujte [požadavky](getting-started/requirements.md).
    2. Postupujte podle [instalační průvodce](getting-started/installation.md).
    3. Vyplňte [první nastavení](getting-started/first-setup.md).

=== "Stávající instalace"

    1. Přečtěte si [průvodce upgradem](operations/upgrading.md).
    2. Zálohujte databázi i konfiguraci.
    3. Zkontrolujte [poznámky k vydání 1.12.2](reference/release-notes.md).

=== "Potřebuji něco nakonfigurovat"

    Začněte s [přehled konfigurace](admin-guide/configuration.md) a poté pomocí [odkaz na konfiguraci](reference/configuration.md) vyhledejte příslušné nastavení.

!!! info "Dokumentace specifická pro vydání"

    Tato příručka popisuje MRBS 1.12.2. Nastavení a chování ve vývojové větvi nebo ve starších verzích se mohou lišit.

## Co poskytuje MRBS

- Zobrazení kalendáře dne, týdne, měsíce a roku
- Flexibilní opakované rezervace
- Prevence konfliktů a konfigurovatelné rezervační zásady
- podpora MySQL a PostgreSQL
- Vícenásobné autentizační backendy a úrovně přístupu
- E-mailová oznámení, zprávy a export kalendáře
- Více jazyků a konfigurace podle oblasti

MRBS je distribuován pod licencí GNU General Public License. Zdrojový kód, stahování a sledování problémů jsou k dispozici na [MRBS projekt na GitHubu](https://github.com/meeting-room-booking-system/mrbs-code).