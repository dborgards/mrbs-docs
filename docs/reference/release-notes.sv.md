# Versionsinformation för MRBS 1.12.2

MRBS 1.12.2 släpptes den 26 maj 2026. Den här handboken beskriver just den versionen.

## Säkerhet

Utgåvan innehåller:

- förhindrande av öppna omdirigeringar;
- fixar för potentiella öppna omdirigeringar i flera sökvägar;
- en öppen omdirigeringsfix i kioskläge, spårad som CVE-2026-46688; och
- en importrelaterad server-side request förfalskning, spårad som CVE-2026-46382.

## Kompatibilitet och underhåll

Anmärkningsvärda förändringar inkluderar:

- PHP 8.5 kompatibilitetskorrigeringar;
- förbättrad upptäckt av saknade PDO-drivrutiner;
- rekommendationer för tilläggen `intl` och `mbstring`;
- PHPMailer-uppdateringar;
- förbättringar av lokal och språkhantering; och
- uppdaterad tidszons URL-data.

## Funktionsförbättringar

Utgåvan lägger till eller förbättrar:

- iCalendar-komponenter;
- import och export av anpassade fält;
- standardvärden för anpassade fält för nya poster;
- skiftlägeskänslig sortering av användare;
- bokningspolicyhantering för administratörer; och
- kioskbeteende i multisite-installationer.

För fullständig ändringshistorik, läs filen `NEWS` som levererades med MRBS 1.12.2.

!!! note

    Release notes sammanfattar förändringar; de är inte en ersättning för [uppgraderingsprocedur](../operations/upgrading.md) eller en granskning av lokal konfiguration.
