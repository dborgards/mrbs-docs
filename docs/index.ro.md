---
hide:
  - navigation
  - toc
---

# Săli de ședințe, fără urme de hârtie

MRBS este o aplicație gratuită, bazată pe web, pentru rezervarea sălilor de întâlnire și a altor resurse partajate. Acest manual acoperă **MRBS 1.12.2**.

<div class="grid cards" markdown>

-   :material-rocket-launch-outline:{ .lg .middle } **Instalați MRBS**

    ---

    Pregătiți PHP și o bază de date, instalați aplicația și finalizați configurarea inițială.

    [:octicons-arrow-right-24: Începeți](getting-started/requirements.md)

-   :material-calendar-edit:{ .lg .middle } **Utilizați calendarul**

    ---

    Găsiți o cameră, creați rezervări și gestionați întâlnirile recurente.

    [:octicons-arrow-right-24: Ghid de utilizare](user-guide/calendar.md)

-   :material-shield-account-outline:{ .lg .middle } **Executați instalarea**

    ---

    Configurați zonele, camerele, utilizatorii, autentificarea, e-mailul și politica de rezervare.

    [:octicons-arrow-right-24: Ghid pentru administrator](admin-guide/areas-and-rooms.md)

-   :material-server-security:{ .lg .middle } **Operați în siguranță**

    ---

    Planificați upgrade-uri, asigurați implementarea, remediați problemele și mențineți baza de date.

    [:octicons-arrow-right-24: Ghid de operațiuni](operations/security.md)

</div>

## Alege-ți calea

=== "Instalare noua"

    1. Verificați [cerințe](getting-started/requirements.md).
    2. Urmați [ghid de instalare](getting-started/installation.md).
    3. Completați [prima configurare](getting-started/first-setup.md).

=== "Instalație existentă"

    1. Citiți [ghid de upgrade](operations/upgrading.md).
    2. Faceți copii de rezervă atât pentru baza de date, cât și pentru configurație.
    3. Examinați [Note de lansare 1.12.2](reference/release-notes.md).

=== „Trebuie să configurați ceva”

    Începeți cu [prezentare generală a configurației](admin-guide/configuration.md), apoi utilizați [referință de configurare](reference/configuration.md) pentru a localiza setarea relevantă.

!!! info „Documentație specifică versiunii”

    Acest manual descrie MRBS 1.12.2. Setările și comportamentul pe ramura de dezvoltare sau în versiunile mai vechi pot diferi.

## Ce oferă MRBS

- Vizualizări calendaristice de zi, săptămână, lună și an
- Rezervări recurente flexibile
- Prevenirea conflictelor și politici de rezervare configurabile
- Asistență MySQL și PostgreSQL
- Mai multe backend-uri de autentificare și niveluri de acces
- Notificări prin e-mail, rapoarte și export de calendar
- Mai multe limbi și configurație pe zonă

MRBS este distribuit sub licența publică generală GNU. Codul sursă, descărcările și urmărirea problemelor sunt disponibile de la [MRBS proiect pe GitHub](https://github.com/meeting-room-booking-system/mrbs-code).