---
hide:
  - navigation
  - toc
---

# Kokoustilat, ilman paperipolkua

MRBS on ilmainen verkkopohjainen sovellus kokoushuoneiden ja muiden jaettujen resurssien varaamiseen. Tämä opas kattaa **MRBS 1.12.2**.

<div class="grid cards" markdown>

-   :material-rocket-launch-outline:{ .lg .middle } **Asenna MRBS**

    ---

    Valmistele PHP ja tietokanta, asenna sovellus ja viimeistele alkuasetukset.

    [:octicons-arrow-right-24: Aloita](getting-started/requirements.md)

-   :material-calendar-edit:{ .lg .middle } **Käytä kalenteria**

    ---

    Etsi huone, luo varauksia ja hallinnoi toistuvia kokouksia.

    [:octicons-arrow-right-24: Käyttöopas](user-guide/calendar.md)

-   :material-shield-account-outline:{ .lg .middle } **Suorita asennus**

    ---

    Määritä alueet, huoneet, käyttäjät, todennus, sähköposti ja varauskäytännöt.

    [:octicons-arrow-right-24: Järjestelmänvalvojan opas](admin-guide/areas-and-rooms.md)

-   :material-server-security:{ .lg .middle } **Käytä turvallisesti**

    ---

    Suunnittele päivitykset, suojaa käyttöönotto, tee vianmääritys ja ylläpidä tietokantaa.

    [:octicons-arrow-right-24: Käyttöopas](operations/security.md)

</div>

## Valitse polkusi

=== "Uusi asennus"

    1. Tarkista [vaatimukset](getting-started/requirements.md).
    2. Seuraa numeroa [asennusohje](getting-started/installation.md).
    3. Täytä [ensimmäinen asetus](getting-started/first-setup.md).

=== "Olemassa oleva asennus"

    1. Lue [päivitysopas](operations/upgrading.md).
    2. Varmuuskopioi sekä tietokanta että kokoonpano.
    3. Tarkista numero [1.12.2 julkaisutiedot](reference/release-notes.md).

=== "Tarvitsee konfiguroida jotain"

    Aloita numerolla [kokoonpanon yleiskatsaus](admin-guide/configuration.md) ja käytä sitten numeroa [konfigurointiviittaus](reference/configuration.md) oikean asetuksen etsimiseen.

!!! info "Julkaisukohtainen dokumentaatio"

    Tässä oppaassa kuvataan MRBS 1.12.2. Asetukset ja käyttäytyminen kehityshaaralla tai vanhemmissa julkaisuissa voivat vaihdella.

## Mitä MRBS tarjoaa

- Päivä-, viikko-, kuukausi- ja vuosikalenterinäkymät
- Joustavat toistuvat varaukset
- Ristiriitojen ehkäisy ja konfiguroitavat varauskäytännöt
- MySQL ja PostgreSQL tuki
- Useita todennustaustaohjelmia ja käyttöoikeustasoja
- Sähköposti-ilmoitukset, raportit ja kalenterin vienti
- Useita kieliä ja aluekohtainen määritys

MRBS on jaettu GNU General Public License -lisenssillä. Lähdekoodi, lataukset ja ongelmien seuranta ovat saatavilla numerosta [MRBS projekti GitHubissa](https://github.com/meeting-room-booking-system/mrbs-code).