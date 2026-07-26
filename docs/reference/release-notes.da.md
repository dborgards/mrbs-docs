# MRBS 1.12.2 release notes

MRBS 1.12.2 blev udgivet den 26. maj 2026. Denne manual er skrevet til den udgivelse.

## Sikkerhed

Udgivelsen inkluderer:

- forebyggelse af åbne omdirigeringer;
- rettelser til potentielle åbne omdirigeringer i flere stier;
- en åben redirect-fix i kiosktilstand, sporet som CVE-2026-46688; og
- en import-relateret server-side anmodning forfalskning rettelse, sporet som CVE-2026-46382.

## Kompatibilitet og vedligeholdelse

Bemærkelsesværdige ændringer omfatter:

- PHP 8.5 kompatibilitetsrettelser;
- forbedret detektion af manglende PDO-drivere;
- anbefalinger til udvidelserne `intl` og `mbstring`;
- PHPMailer opdateringer;
- forbedringer af lokalitet og sproghåndtering; og
- opdaterede tidszone-URL-data.

## Funktionelle forbedringer

Udgivelsen tilføjer eller forbedrer:

- iCalendar komponenter;
- import og eksport af brugerdefinerede felter;
- standardværdier for nyindtastede brugerdefinerede felter;
- brugersortering, der ikke skelner mellem store og små bogstaver;
- håndtering af bookingpolitik for administratorer; og
- kiosk adfærd i multisite installationer.

For den komplette ændringshistorik skal du læse filen `NEWS`, der blev leveret med MRBS 1.12.2.

!!! note

    Udgivelsesbemærkninger opsummerer ændringer; de er ikke en erstatning for [opgraderingsprocedure](../operations/upgrading.md) eller en gennemgang af lokal konfiguration.