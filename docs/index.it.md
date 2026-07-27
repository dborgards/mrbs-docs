---
hide:
  - navigation
  - toc
---

# Prenotazione delle sale riunioni, senza moduli cartacei

MRBS è un'applicazione gratuita basata sul Web per la prenotazione di sale riunioni e altre risorse condivise. Questo manuale riguarda **MRBS 1.12.2**.

<div class="grid cards" markdown>

-   :material-rocket-launch-outline:{ .lg .middle } **Installa MRBS**

    ---

    Preparare PHP e un database, installare l'applicazione e completare la configurazione iniziale.

    [:octicons-arrow-right-24: Inizia](getting-started/requirements.md)

-   :material-calendar-edit:{ .lg .middle } **Usa il calendario**

    ---

    Trova una sala, crea prenotazioni e gestisci riunioni ricorrenti.

    [:octicons-arrow-right-24: Guida per l'utente](user-guide/calendar.md)

-   :material-shield-account-outline:{ .lg .middle } **Esegui l'installazione**

    ---

    Configura aree, sale, utenti, autenticazione, e-mail e policy di prenotazione.

    [:octicons-arrow-right-24: Guida per l'amministratore](admin-guide/areas-and-rooms.md)

-   :material-server-security:{ .lg .middle } **Operare in sicurezza**

    ---

    Pianifica gli aggiornamenti, proteggi la distribuzione, risolvi i problemi e gestisci il database.

    [:octicons-arrow-right-24: Guida operativa](operations/security.md)

</div>

## Scegli il tuo percorso

=== "Nuova installazione"

    1. Controlla il [requisiti](getting-started/requirements.md).
    2. Segui il [guida all'installazione](getting-started/installation.md).
    3. Completa [prima configurazione](getting-started/first-setup.md).

=== "Installazione esistente"

    1. Leggi il [guida all'aggiornamento](operations/upgrading.md).
    2. Eseguire il backup sia del database che della configurazione.
    3. Rivedi il [Note sulla versione 1.12.2](reference/release-notes.md).

=== "È necessario configurare qualcosa"

    Inizia con [panoramica della configurazione](admin-guide/configuration.md), quindi utilizza [riferimento alla configurazione](reference/configuration.md) per individuare l'impostazione pertinente.

!!! info "Documentazione specifica della release"

    Questo manuale descrive MRBS 1.12.2. Le impostazioni e il comportamento nel ramo di sviluppo o nelle versioni precedenti potrebbero differire.

## Cosa offre MRBS

- Visualizzazioni del calendario per giorno, settimana, mese e anno
- Prenotazioni ricorrenti flessibili
- Prevenzione dei conflitti e politiche di prenotazione configurabili
- MySQL e PostgreSQL supporto
- Backend di autenticazione multipli e livelli di accesso
- Notifiche e-mail, report ed esportazione del calendario
- Più lingue e configurazione per area

MRBS è distribuito sotto la GNU General Public License. Il codice sorgente, i download e il monitoraggio dei problemi sono disponibili presso [MRBS progetto su GitHub](https://github.com/meeting-room-booking-system/mrbs-code).
