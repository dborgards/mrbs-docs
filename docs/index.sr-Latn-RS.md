---
hide:
  - navigation
  - toc
---

# Sobe za sastanke, bez papirnog traga

MRBS je besplatna aplikacija zasnovana na vebu za rezervisanje sala za sastanke i drugih zajedničkih resursa. Ovaj priručnik pokriva **MRBS 1.12.2**.

<div class="grid cards" markdown>

-   :material-rocket-launch-outline:{ .lg .middle } **Instaliraj MRBS**

    ---

    Pripremite PHP i bazu podataka, instalirajte aplikaciju i dovršite početno podešavanje.

    [:octicons-arrow-right-24: Započnite](getting-started/requirements.md)

-   :material-calendar-edit:{ .lg .middle } **Koristite kalendar**

    ---

    Pronađite sobu, napravite rezervacije i upravljajte sastancima koji se ponavljaju.

    [:octicons-arrow-right-24: Uputstvo za upotrebu](user-guide/calendar.md)

-   :material-shield-account-outline:{ .lg .middle } **Pokrenite instalaciju**

    ---

    Konfigurišite oblasti, sobe, korisnike, autentifikaciju, e-poštu i politiku rezervacije.

    [:octicons-arrow-right-24: Administratorski vodič](admin-guide/areas-and-rooms.md)

-   :material-server-security:{ .lg .middle } **Radite bezbedno**

    ---

    Planirajte nadogradnje, obezbedite primenu, rešavajte probleme i održavajte bazu podataka.

    [:octicons-arrow-right-24: Operativni vodič](operations/security.md)

</div>

## Izaberite svoj put

=== "Nova instalacija"

    1. Proverite [zahtevima](getting-started/requirements.md).
    2. Pratite [uputstvo za instalaciju](getting-started/installation.md).
    3. Popunite [prvo podešavanje](getting-started/first-setup.md).

=== "Postojeća instalacija"

    1. Pročitajte [vodič za nadogradnju](operations/upgrading.md).
    2. Napravite rezervnu kopiju baze podataka i konfiguracije.
    3. Pregledajte [1.12.2 beleške o izdanju](reference/release-notes.md).

=== „Treba nešto da konfigurišem“

    Počnite sa [pregled konfiguracije](admin-guide/configuration.md), a zatim koristite [referenca konfiguracije](reference/configuration.md) da biste locirali relevantno podešavanje.

!!! info „Dokumentacija specifična za izdanje“

    Ovaj priručnik opisuje MRBS 1.12.2. Podešavanja i ponašanje u razvojnoj grani ili u starijim izdanjima mogu se razlikovati.

## Šta pruža MRBS

- Prikazi kalendara dana, nedelje, meseca i godine
- Fleksibilne ponavljajuće rezervacije
- Sprečavanje konflikata i pravila rezervacije koja se mogu konfigurisati
- MySQL i PostgreSQL podrška
- Višestruka pozadina autentifikacije i nivoi pristupa
- Obaveštenja e-poštom, izveštaji i izvoz kalendara
- Više jezika i konfiguracija po oblasti

MRBS se distribuira pod GNU opštom javnom licencom. Izvorni kod, preuzimanja i praćenje problema dostupni su na [MRBS projekat na GitHub-u](https://github.com/meeting-room-booking-system/mrbs-code).