---
hide:
  - navigation
  - toc
---

# Rezervácia zasadacích miestností bez papiera

MRBS je bezplatná webová aplikácia na rezerváciu zasadacích miestností a iných zdieľaných zdrojov. Táto príručka sa vzťahuje na **MRBS 1.12.2**.

<div class="grid cards" markdown>

-   :material-rocket-launch-outline:{ .lg .middle } **Inštalovať MRBS**

    ---

    Pripravte si PHP a databázu, nainštalujte aplikáciu a dokončite úvodné nastavenie.

    [:octicons-arrow-right-24: Začnite](getting-started/requirements.md)

-   :material-calendar-edit:{ .lg .middle } **Použite kalendár**

    ---

    Nájdite miestnosť, vytvorte rezervácie a spravujte opakujúce sa stretnutia.

    [:octicons-arrow-right-24: Používateľská príručka](user-guide/calendar.md)

-   :material-shield-account-outline:{ .lg .middle } **Spustite inštaláciu**

    ---

    Nakonfigurujte oblasti, miestnosti, používateľov, autentifikáciu, e-mail a politiku rezervácie.

    [:octicons-arrow-right-24: Príručka správcu](admin-guide/areas-and-rooms.md)

-   :material-server-security:{ .lg .middle } **Práca bezpečne**

    ---

    Plánujte aktualizácie, zabezpečte nasadenie, odstraňovajte problémy a udržiavajte databázu.

    [:octicons-arrow-right-24: Prevádzková príručka](operations/security.md)

</div>

## Vyberte si cestu

=== "Nová inštalácia"

    1. Skontrolujte [požiadavky](getting-started/requirements.md).
    2. Postupujte podľa [návodu na inštaláciu](getting-started/installation.md).
    3. Dokončite [prvé nastavenie](getting-started/first-setup.md).

=== "Existujúca inštalácia"

    1. Prečítajte si [sprievodcu inováciou](operations/upgrading.md).
    2. Zálohujte databázu aj konfiguráciu.
    3. Pozrite si [poznámky k vydaniu 1.12.2](reference/release-notes.md).

=== "Potrebujem niečo nakonfigurovať"

    Začnite s [prehľadom konfigurácie](admin-guide/configuration.md), potom použite [referenčnú príručku konfigurácie](reference/configuration.md) na vyhľadanie príslušného nastavenia.

!!! info "Dokumentácia špecifická pre vydanie"

    Táto príručka popisuje MRBS 1.12.2. Nastavenia a správanie vo vývojovej vetve alebo v starších vydaniach sa môžu líšiť.

## Čo poskytuje MRBS

- Zobrazenie kalendára dňa, týždňa, mesiaca a roka
- Flexibilné opakujúce sa rezervácie
- Predchádzanie konfliktom a konfigurovateľné zásady rezervácie
- podpora MySQL a PostgreSQL
- Viaceré overovacie servery a úrovne prístupu
- E-mailové upozornenia, prehľady a export kalendára
- Viac jazykov a konfigurácia podľa oblasti

MRBS je distribuovaný pod licenciou GNU General Public License. Zdrojový kód, sťahovanie a sledovanie problémov sú dostupné na [Projekt MRBS na GitHub](https://github.com/meeting-room-booking-system/mrbs-code).
