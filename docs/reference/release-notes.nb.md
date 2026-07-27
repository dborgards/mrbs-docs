# MRBS 1.12.2 versjonsnotater

MRBS 1.12.2 ble utgitt 26. mai 2026. Denne håndboken er skrevet for den utgivelsen.

## Sikkerhet

Utgivelsen inkluderer:

- forebygging av åpne omdirigeringer;
- rettelser for potensielle åpne omdirigeringer i flere baner;
- en kiosk-modus åpen omdirigering, sporet som CVE-2026-46688; og
- en importrelatert forespørselsforfalskning på serversiden, sporet som CVE-2026-46382.

## Kompatibilitet og vedlikehold

Viktige endringer inkluderer:

- PHP 8.5 kompatibilitetsrettinger;
- forbedret deteksjon av manglende PDO-drivere;
- anbefalinger for utvidelsene `intl` og `mbstring`;
- PHPMailer-oppdateringer;
- forbedringer av lokalitet og språkhåndtering; og
- oppdaterte URL-data for tidssone.

## Funksjonelle forbedringer

Utgivelsen legger til eller forbedrer:

- iCalendar komponenter;
- import og eksport av egendefinerte felt;
- standardverdier for egendefinerte felter med ny oppføring;
- brukersortering uten store og små bokstaver;
- håndtering av bookingpolicy for administratorer; og
- kiosk-atferd i flerstedsinstallasjoner.

For fullstendig endringshistorikk, les `NEWS`-filen som ble levert med MRBS 1.12.2.

!!! note

    Utgivelsesnotater oppsummerer endringer; de er ikke en erstatning for [oppgraderingsprosedyre](../operations/upgrading.md) eller en gjennomgang av lokal konfigurasjon.