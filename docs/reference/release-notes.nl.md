# Releaseopmerkingen voor MRBS 1.12.2

MRBS 1.12.2 is uitgebracht op 26 mei 2026. Deze handleiding is voor die release geschreven.

## Beveiliging

De uitgave omvat:

- preventie van open omleidingen;
- oplossingen voor mogelijke open omleidingen op verschillende paden;
- een oplossing voor een open omleiding in de kioskmodus, bijgehouden als CVE-2026-46688; en
- een importgerelateerde oplossing voor vervalsing van verzoeken aan de serverzijde, bijgehouden als CVE-2026-46382.

## Compatibiliteit en onderhoud

Opmerkelijke veranderingen zijn onder meer:

- PHP 8.5 compatibiliteitsoplossingen;
- verbeterde detectie van ontbrekende PDO stuurprogramma's;
- aanbevelingen voor de extensies `intl` en `mbstring`;
- PHPMailer-updates;
- verbeteringen in de locale- en taalbehandeling; en
- bijgewerkte tijdzone-URL-gegevens.

## Functionele verbeteringen

De release voegt het volgende toe of verbetert:

- iCalendar-componenten;
- import en export van aangepaste velden;
- standaardwaarden voor aangepaste velden voor nieuwe invoer;
- hoofdletterongevoelige gebruikerssortering;
- afhandeling van boekingsbeleid voor beheerders; en
- kioskgedrag in installaties op meerdere locaties.

Voor de volledige wijzigingsgeschiedenis leest u het bestand `NEWS` dat is meegeleverd met MRBS 1.12.2.

!!! note

    Releaseopmerkingen vatten de wijzigingen samen; ze zijn geen vervanging voor [upgradeprocedure](../operations/upgrading.md) of een overzicht van de lokale configuratie.
