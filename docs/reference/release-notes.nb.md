# MRBS 1.14.2 versjonsnotater

[Oppgradering](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

## [1.14.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.2) · 2026-12-23

- [Økter med informasjonskapsler](../operations/upgrading.md#cookie-upgrade) · MRBS ignorerer den gamle, offentlig kjente signeringsnøkkelen og knytter som standard økter med informasjonskapsler til klientens IP-adresse.
- Hver økt med informasjonskapsler beholder sitt eget utløpstidspunkt. Lagring av en økt legger ikke lenger til rader i `variables`.
- [Multisite](../operations/multisite.md) · Oppgi ett mappenavn i `site`. MRBS svarer med HTTP 403 ved `.`, `..` eller navn med `/`, `\` eller en nullbyte.
- [`$auth['log_credentials']`](../operations/security.md#credentials) · Som standard skjuler MRBS brukernavn, passord og nøkler for tilbakestilling av passord og rapporter i GET- og POST-data i feilloggen.

## [1.14.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.1) · 2026-12-23

- [Importer en kalender via URL](../operations/upgrading.md#calendar-url) · Bruk den endelige HTTP- eller HTTPS-adressen. Vertsnavnet må bare peke på offentlige IP-adresser, og nettserveren må kunne kontakte verten direkte. MRBS følger ikke omdirigeringer.
- MRBS blokkerer omdirigeringer til andre nettsteder via manipulerte innloggingslenker.
- Brukeradministratorer kan ikke redigere kontoer med høyere tilgangsnivå enn sitt eget.
- MRBS kontrollerer retten til å redigere den opprinnelige bestillingen før detaljer sendes på e-post. Hvis endringen rulles tilbake, fjernes varsler fra køen.
- [`$vocab_override`](../admin-guide/text-and-translations.md#calendar-messages) · Importmeldinger om nye områder, rom og antall hendelser bruker nå MessageFormatter. ICU-syntaksen for apostrofer fungerer også uten `intl`.

## [1.14.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.0) · 2026-12-20

- Denne versjonen retter XSS-feil i meldinger ved kalenderimport og i utskriftsvisningen i DataTables.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)
- Metoden [`config`](../authentication/index.md) har ikke lenger eksempelkontoer. Legg inn egne brukere i `$auth['user']` i `config.inc.php`.
  [GHSA-jvcm-rprf-v8w7](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-jvcm-rprf-v8w7)
- [LDAP](../authentication/ldap.md)-pålogging med passord krever som standard LDAPS eller StartTLS. Hvis StartTLS mislykkes, avvises tilkoblingen alltid.
  [GHSA-hrcp-5jwx-32hx](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-hrcp-5jwx-32hx) · [GHSA-xggv-4m88-cf5m](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-xggv-4m88-cf5m)
- [POP3](../authentication/external.md#pop3) med USER/PASS krever som standard en kryptert tilkobling.
  [GHSA-956r-34r9-jw6q](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-956r-34r9-jw6q) · [GHSA-42hc-9jg8-4w97](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42hc-9jg8-4w97)
- [SMTP](../admin-guide/email.md) med autentisering krever som standard TLS. Hvis `$smtp_settings['secure']` er tom, brukes STARTTLS.
  [GHSA-4f28-36q2-hxv8](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-4f28-36q2-hxv8)
- Fjern gamle kopier av `checklang.php` fra webkatalogen. Kjør [`check_language.php`](../admin-guide/text-and-translations.md) på en testkopi. Bare administratorer som står i `$auth['check_language_users']`, har tilgang.
  [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)
- Docker · `MRBS_CHECK_LANGUAGE_USERS` → `$auth['check_language_users']`
- Meldinger om bestillingsgrenser, antall påmeldte og tilbakestilling av passord bruker nå MessageFormatter. Eldre `sprintf`-mønstre i `$vocab_override` virker fortsatt, men gir en advarsel om foreldet syntaks ved navngitte verdier.
- Lagre `$db_login` og `$db_password` i en fil utenfor nettroten. Last den inn i [`config.inc.php`](../admin-guide/config-file.md) med en absolutt sti.
- Guzzle 7.19.1 · Promises 2.6.2 · PSR-7 2.13.8

## [1.13.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.3) · 2026-12-12

- Ved kalenderimport koder MRBS filnavn før visning for å hindre XSS. [GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp)
- En databasetransaksjon hindrer at samtidige forespørsler dobbeltbestiller samme rom på samme tidspunkt.
- Skjemaet kontrollerer maksimal varighet på nytt når bestillingstypen endres. Angi unntak separat for klokkeslett og perioder.
- Rom kan igjen få nytt navn med PostgreSQL. Feilmeldinger for områder viser spesialtegn riktig. [#4097](https://github.com/meeting-room-booking-system/mrbs-code/issues/4097)
- PHPMailer 7.5.0 · DataTables 3.1.6 · Buttons 4.1.4

## [1.13.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.2) · 2026-11-28

- NetWare (`nw`) · [GHSA-r36v-wm3p-29q6](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r36v-wm3p-29q6)
- POP3 · [GHSA-r4hh-fv49-vh6c](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r4hh-fv49-vh6c)
- Bruk en tabell for argumenter med mellomrom i `ext` og `nw`. Strenger deles ved blanktegn, også innenfor anførselstegn.
- Fjern `$clipped`. Månedsvisningen bruker fortsatt `$clipped_month`.

## [1.13.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.1) · 2026-11-21

- MessageFormatter · [Ta vare på erstatningsmarkører](../admin-guide/text-and-translations.md)
- [`$auth['session_php']['use_internal_php_handler']`](../admin-guide/config-file.md)

## [1.13.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.0) · 2026-11-12

- Med `db` krever tilbakestilling av passord en fullstendig offentlig URL i `$url_base` med protokoll, vert og sti. Ellers skjules lenken og forespørsler sendes tilbake til innlogging. [GHSA-73cv-hx7f-9v27](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-73cv-hx7f-9v27)
- CSV-eksport setter en apostrof foran tekst som begynner med `=`, `+`, `-`, `@`, `TAB`, `CR`. Tall endres ikke. [GHSA-9rvp-v4ff-wpwr](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-9rvp-v4ff-wpwr)
- Bare bestillingsadministratorer kan be om mer informasjon. Vanlige brukere kan bare sende påminnelser om egne bestillinger. [GHSA-rgxh-mqpj-353h](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rgxh-mqpj-353h)
- LDAP · `ldap_escape()` · [GHSA-r543-f38c-cq6v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r543-f38c-cq6v)

## [1.12.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.12.3) · 2026-11-07

- `ext` · [GHSA-m25x-gcj8-36f9](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-m25x-gcj8-36f9)
- XSS · [GHSA-5wqw-q7gh-j65v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-5wqw-q7gh-j65v)
- [`$auth['db']['unique_email']`](../authentication/database.md)
- [`$auth['session_php']['user_refresh_interval']`](../admin-guide/config-file.md)