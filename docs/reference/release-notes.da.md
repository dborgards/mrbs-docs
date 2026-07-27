# Udgivelsesnoter til MRBS 1.12.2

MRBS 1.12.2 blev udgivet den 26. maj 2026. Denne manual er skrevet til den udgivelse.

## Sikkerhed

Udgivelsen inkluderer:

- forebyggelse af åbne omdirigeringer;
- rettelser til potentielle åbne omdirigeringer i flere stier;
- en rettelse af åben omdirigering i kiosktilstand, registreret som CVE-2026-46688;
- en rettelse af importrelateret forfalskning af anmodninger på serversiden, registreret som CVE-2026-46382.

## Kompatibilitet og vedligeholdelse

Bemærkelsesværdige ændringer omfatter:

- rettelser af kompatibiliteten med PHP 8.5;
- forbedret detektion af manglende PDO-drivere;
- anbefalinger til udvidelserne `intl` og `mbstring`;
- opdateringer til PHPMailer;
- forbedringer af lokalitet og sproghåndtering; og
- opdaterede tidszone-URL-data.

## Funktionelle forbedringer

Udgivelsen tilføjer eller forbedrer:

- iCalendar-komponenter;
- import og eksport af brugerdefinerede felter;
- standardværdier for nyindtastede brugerdefinerede felter;
- brugersortering, der ikke skelner mellem store og små bogstaver;
- håndtering af bookingregler for administratorer;
- kioskadfærd i installationer med flere websteder.

For den komplette ændringshistorik skal du læse filen `NEWS`, der blev leveret med MRBS 1.12.2.

!!! note

    Udgivelsesnoterne opsummerer ændringerne; de erstatter ikke [opgraderingsproceduren](../operations/upgrading.md) eller en gennemgang af den lokale konfiguration.
