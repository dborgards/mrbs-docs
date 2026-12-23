# Udgivelsesnoter til MRBS 1.14.2

[Opgradering](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

## [1.14.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.2) · 2026-12-23

- [Sessioner med cookies](../operations/upgrading.md#cookie-upgrade) · MRBS ignorerer den gamle, offentligt kendte signeringsnøgle og knytter som standard cookiesessioner til klientens IP-adresse.
- Hver cookiesession beholder sit eget udløbstidspunkt. Når en session gemmes, tilføjes der ikke længere rækker i `variables`.
- [Multisite](../operations/multisite.md) · Angiv ét mappenavn i `site`. MRBS svarer med HTTP 403 ved `.`, `..` eller navne med `/`, `\` eller en nulbyte.
- [`$auth['log_credentials']`](../operations/security.md#credentials) · MRBS skjuler som standard brugernavne, adgangskoder og nøgler til nulstilling af adgangskoder og rapporter i fejlloggens GET- og POST-data.

## [1.14.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.1) · 2026-12-23

- [Importér en kalender via URL](../operations/upgrading.md#calendar-url) · Brug den endelige HTTP- eller HTTPS-URL. Værtsnavnet må kun pege på offentlige IP-adresser, og webserveren skal kunne kontakte værten direkte. MRBS følger ikke omdirigeringer.
- MRBS blokerer omdirigeringer til andre websteder via manipulerede loginlinks.
- Brugeradministratorer kan ikke redigere konti med et højere adgangsniveau end deres eget.
- MRBS kontrollerer retten til at redigere den oprindelige reservation, før der sendes oplysninger via e-mail. Hvis ændringen rulles tilbage, slettes ventende meddelelser.
- [`$vocab_override`](../admin-guide/text-and-translations.md#calendar-messages) · Importmeddelelser om nye områder, lokaler og antal begivenheder bruger nu MessageFormatter. ICU-syntaksen for apostroffer virker også uden `intl`.

## [1.14.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.0) · 2026-12-20

- Denne version retter XSS-fejl i meddelelser ved kalenderimport og i udskriftsvisningen i DataTables.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)
- Metoden [`config`](../authentication/index.md) indeholder ikke længere eksempelkonti. Angiv dine egne brugere i `$auth['user']` i `config.inc.php`.
  [GHSA-jvcm-rprf-v8w7](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-jvcm-rprf-v8w7)
- [LDAP](../authentication/ldap.md)-login med adgangskode kræver som standard LDAPS eller StartTLS. Hvis StartTLS mislykkes, afvises forbindelsen altid.
  [GHSA-hrcp-5jwx-32hx](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-hrcp-5jwx-32hx) · [GHSA-xggv-4m88-cf5m](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-xggv-4m88-cf5m)
- [POP3](../authentication/external.md#pop3) med USER/PASS kræver som standard en krypteret forbindelse.
  [GHSA-956r-34r9-jw6q](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-956r-34r9-jw6q) · [GHSA-42hc-9jg8-4w97](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42hc-9jg8-4w97)
- [SMTP](../admin-guide/email.md) med godkendelse kræver som standard TLS. Hvis `$smtp_settings['secure']` er tom, bruges STARTTLS.
  [GHSA-4f28-36q2-hxv8](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-4f28-36q2-hxv8)
- Fjern alle gamle kopier af `checklang.php` fra webmappen. Kør [`check_language.php`](../admin-guide/text-and-translations.md) på en testkopi. Kun administratorer på listen i `$auth['check_language_users']` har adgang.
  [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)
- Docker · `MRBS_CHECK_LANGUAGE_USERS` → `$auth['check_language_users']`
- Beskeder om bookinggrænser, antal tilmeldte og nulstilling af adgangskoder bruger nu MessageFormatter. Ældre `sprintf`-mønstre i `$vocab_override` virker stadig, men giver en advarsel om forældet syntaks ved navngivne værdier.
- Gem `$db_login` og `$db_password` i en fil uden for webroden. Indlæs den i [`config.inc.php`](../admin-guide/config-file.md) med en absolut sti.
- Guzzle 7.19.1 · Promises 2.6.2 · PSR-7 2.13.8

## [1.13.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.3) · 2026-12-12

- Ved kalenderimport beskytter MRBS mod XSS ved at kode filnavne før visning. [GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp)
- En databasetransaktion forhindrer samtidige forespørgsler i at dobbeltbooke samme lokale.
- Formularen kontrollerer den maksimale varighed igen, når bookingtypen ændres. Angiv undtagelser særskilt for tid og perioder.
- Lokaler kan igen omdøbes med PostgreSQL. Områdefejl viser specialtegn korrekt. [#4097](https://github.com/meeting-room-booking-system/mrbs-code/issues/4097)
- PHPMailer 7.5.0 · DataTables 3.1.6 · Buttons 4.1.4

## [1.13.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.2) · 2026-11-28

- NetWare (`nw`) · [GHSA-r36v-wm3p-29q6](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r36v-wm3p-29q6)
- POP3 · [GHSA-r4hh-fv49-vh6c](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r4hh-fv49-vh6c)
- Brug et array til argumenter med mellemrum i `ext` og `nw`. Strenge opdeles ved blanktegn, også inden for anførselstegn.
- Fjern `$clipped`. Månedsvisningen bruger stadig `$clipped_month`.

## [1.13.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.1) · 2026-11-21

- MessageFormatter · [Bevar substitutionsmarkører](../admin-guide/text-and-translations.md)
- [`$auth['session_php']['use_internal_php_handler']`](../admin-guide/config-file.md)

## [1.13.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.0) · 2026-11-12

- Ved `db` kræver nulstilling af adgangskoder en fuld offentlig URL i `$url_base` med protokol, vært og sti. Ellers skjules linket, og anmodninger sendes tilbage til login. [GHSA-73cv-hx7f-9v27](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-73cv-hx7f-9v27)
- CSV-eksport sætter en apostrof foran tekst, der starter med `=`, `+`, `-`, `@`, `TAB`, `CR`. Tal ændres ikke. [GHSA-9rvp-v4ff-wpwr](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-9rvp-v4ff-wpwr)
- Kun bookingadministratorer kan bede om flere oplysninger. Almindelige brugere kan kun sende påmindelser om egne bookinger. [GHSA-rgxh-mqpj-353h](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rgxh-mqpj-353h)
- LDAP · `ldap_escape()` · [GHSA-r543-f38c-cq6v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r543-f38c-cq6v)

## [1.12.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.12.3) · 2026-11-07

- `ext` · [GHSA-m25x-gcj8-36f9](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-m25x-gcj8-36f9)
- XSS · [GHSA-5wqw-q7gh-j65v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-5wqw-q7gh-j65v)
- [`$auth['db']['unique_email']`](../authentication/database.md)
- [`$auth['session_php']['user_refresh_interval']`](../admin-guide/config-file.md)
