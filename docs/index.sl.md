---
hide:
  - navigation
  - toc
---

# Rezervacija sejnih sob brez papirja

MRBS je brezplačna spletna aplikacija za rezervacijo sejnih sob in drugih skupnih virov. Ta priročnik zajema **MRBS 1.12.2**.

<div class="grid cards" markdown>

-   :material-rocket-launch-outline:{ .lg .middle } **Namesti MRBS**

    ---

    Pripravite PHP in bazo podatkov, namestite aplikacijo in dokončajte začetno nastavitev.

    [:octicons-arrow-right-24: Začnite](getting-started/requirements.md)

-   :material-calendar-edit:{ .lg .middle } **Uporabi koledar**

    ---

    Poiščite sobo, ustvarite rezervacije in upravljajte ponavljajoče se sestanke.

    [:octicons-arrow-right-24: Navodila za uporabo](user-guide/calendar.md)

-   :material-shield-account-outline:{ .lg .middle } **Zaženi svojo namestitev**

    ---

    Konfigurirajte področja, sobe, uporabnike, preverjanje pristnosti, e-pošto in politiko rezervacij.

    [:octicons-arrow-right-24: Vodnik za skrbnike](admin-guide/areas-and-rooms.md)

-   :material-server-security:{ .lg .middle } **Deluj varno**

    ---

    Načrtujte nadgradnje, zavarujte uvajanje, odpravljajte težave in vzdržujte bazo podatkov.

    [:octicons-arrow-right-24: Operativni vodnik](operations/security.md)

</div>

## Izberite svojo pot

=== "Nova namestitev"

    1. Preverite [zahteve](getting-started/requirements.md).
    2. Sledite [vodniku za namestitev](getting-started/installation.md).
    3. Dokončajte [prvo nastavitev](getting-started/first-setup.md).

=== "Obstoječa namestitev"

    1. Preberite [vodnik za nadgradnjo](operations/upgrading.md).
    2. Varnostno kopirajte bazo podatkov in konfiguracijo.
    3. Preglejte [opombe ob izdaji 1.12.2](reference/release-notes.md).

=== "Nekaj moram konfigurirati"

    Začnite s [pregledom konfiguracije](admin-guide/configuration.md), nato uporabite [referenčno dokumentacijo konfiguracije](reference/configuration.md), da poiščete ustrezno nastavitev.

!!! info "Dokumentacija za izdajo"

    Ta priročnik opisuje MRBS 1.12.2. Nastavitve in vedenje v razvojni veji ali v starejših izdajah se lahko razlikujejo.

## Kaj ponuja MRBS

- Dnevni, tedenski, mesečni in letni koledarski pogledi
- Prilagodljive ponavljajoče se rezervacije
- Preprečevanje konfliktov in nastavljive politike rezervacij
- podpora za MySQL in PostgreSQL
- Več ozadij za preverjanje pristnosti in ravni dostopa
- E-poštna obvestila, poročila in izvoz koledarja
- Več jezikov in konfiguracija po področjih

MRBS se distribuira pod splošno javno licenco GNU. Izvorna koda, prenosi in sledenje težavam so na voljo na [Projekt MRBS na GitHubu](https://github.com/meeting-room-booking-system/mrbs-code).
