---
hide:
  - navigation
  - toc
---

# Rezervace místností bez papírování

MRBS je bezplatná webová aplikace pro rezervaci zasedacích místností a dalších sdílených zdrojů. Tato příručka se vztahuje na **MRBS 1.12.2**.

<div class="grid cards" markdown>

-   :material-rocket-launch-outline:{ .lg .middle } **Nainstalujte MRBS**

    ---

    Připravte si PHP a databázi, nainstalujte aplikaci a dokončete počáteční nastavení.

    [:octicons-arrow-right-24: Začněte](getting-started/requirements.md)

-   :material-calendar-edit:{ .lg .middle } **Práce s kalendářem**

    ---

    Najděte místnost, vytvořte rezervaci a spravujte opakované schůzky.

    [:octicons-arrow-right-24: Uživatelská příručka](user-guide/calendar.md)

-   :material-shield-account-outline:{ .lg .middle } **Správa instalace**

    ---

    Nastavte oblasti, místnosti, uživatele, ověřování, e-mail a pravidla rezervací.

    [:octicons-arrow-right-24: Příručka správce](admin-guide/areas-and-rooms.md)

-   :material-server-security:{ .lg .middle } **Bezpečný provoz**

    ---

    Plánujte aktualizace, zabezpečte nasazení, řešte problémy a udržujte databázi.

    [:octicons-arrow-right-24: Provozní příručka](operations/security.md)

</div>

## Vyberte si svou cestu

=== "Nová instalace"

    1. Zkontrolujte [požadavky](getting-started/requirements.md).
    2. Postupujte podle [průvodce instalací](getting-started/installation.md).
    3. Dokončete [počáteční nastavení](getting-started/first-setup.md).

=== "Stávající instalace"

    1. Přečtěte si [průvodce upgradem](operations/upgrading.md).
    2. Zálohujte databázi i konfiguraci.
    3. Zkontrolujte [poznámky k vydání 1.12.2](reference/release-notes.md).

=== "Potřebuji něco nakonfigurovat"

    Začněte [přehledem konfigurace](admin-guide/configuration.md) a poté vyhledejte příslušná nastavení v [referenční příručce konfigurace](reference/configuration.md).

!!! info "Dokumentace specifická pro vydání"

    Tato příručka popisuje MRBS 1.12.2. Nastavení a chování ve vývojové větvi nebo ve starších verzích se mohou lišit.

## Co poskytuje MRBS

- Zobrazení kalendáře dne, týdne, měsíce a roku
- Flexibilní opakované rezervace
- Prevence konfliktů a nastavitelná pravidla rezervací
- Podpora databází MySQL a PostgreSQL
- Několik způsobů ověřování a různé úrovně přístupu
- E-mailová oznámení, sestavy a export kalendáře
- Více jazyků a konfigurace podle oblasti

MRBS je šířen pod licencí GNU General Public License. Zdrojový kód, balíčky ke stažení i systém pro hlášení problémů najdete v [projektu MRBS na GitHubu](https://github.com/meeting-room-booking-system/mrbs-code).
