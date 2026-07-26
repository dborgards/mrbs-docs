---
hide:
  - navigation
  - toc
---

# Sales de reunions, sense rastre de paper

MRBS és una aplicació gratuïta basada en web per reservar sales de reunions i altres recursos compartits. Aquest manual cobreix **MRBS 1.12.2**.

<div class="grid cards" markdown>

-   :material-rocket-launch-outline:{ .lg .middle } **Instal·leu MRBS**

    ---

    Prepareu PHP i una base de dades, instal·leu l'aplicació i completeu la configuració inicial.

    [:octicons-arrow-right-24: Comença](getting-started/requirements.md)

-   :material-calendar-edit:{ .lg .middle } **Utilitza el calendari**

    ---

    Cerca una sala, crea reserves i gestiona reunions recurrents.

    [:octicons-arrow-right-24: Guia d'usuari](user-guide/calendar.md)

-   :material-shield-account-outline:{ .lg .middle } **Executeu la vostra instal·lació**

    ---

    Configura àrees, sales, usuaris, autenticació, correu electrònic i política de reserves.

    [:octicons-arrow-right-24: Guia de l'administrador](admin-guide/areas-and-rooms.md)

-   :material-server-security:{ .lg .middle } **Operar amb seguretat**

    ---

    Planifiqueu les actualitzacions, assegureu-vos el desplegament, resoleu problemes i manteniu la base de dades.

    [:octicons-arrow-right-24: Guia d'operacions](operations/security.md)

</div>

## Tria el teu camí

=== "Nova instal·lació"

    1. Comproveu el [requisits](getting-started/requirements.md).
    2. Seguiu el [guia d'instal·lació](getting-started/installation.md).
    3. Completa el [primera configuració](getting-started/first-setup.md).

=== "Instal·lació existent"

    1. Llegeix el [guia d'actualització](operations/upgrading.md).
    2. Feu una còpia de seguretat tant de la base de dades com de la configuració.
    3. Revisa el [Notes de la versió 1.12.2](reference/release-notes.md).

=== "Cal configurar alguna cosa"

    Comença amb el [visió general de la configuració](admin-guide/configuration.md), a continuació, utilitzeu [referència de configuració](reference/configuration.md) per localitzar la configuració corresponent.

!!! info "Documentació específica de la versió"

    Aquest manual descriu MRBS 1.12.2. La configuració i el comportament a la branca de desenvolupament o en versions anteriors poden diferir.

## Què ofereix MRBS

- Visualitzacions del calendari dia, setmana, mes i any
- Reserves recurrents flexibles
- Prevenció de conflictes i polítiques de reserva configurables
- Suport MySQL i PostgreSQL
- Múltiples backends d'autenticació i nivells d'accés
- Notificacions per correu electrònic, informes i exportació de calendari
- Múltiples idiomes i configuració per àrea

MRBS es distribueix sota la Llicència Pública General de GNU. El codi font, les descàrregues i el seguiment de problemes estan disponibles a [Projecte MRBS a GitHub](https://github.com/meeting-room-booking-system/mrbs-code).