# Releaseopmerkingen voor MRBS 1.14.0

[Upgraden](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.0/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.0/UPGRADE.md)

## [1.14.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.0) · 2026-12-20

- Deze versie verhelpt XSS-kwetsbaarheden in meldingen bij het importeren van agenda’s en in de afdrukweergave van DataTables.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)
- De methode [`config`](../authentication/index.md) bevat geen voorbeeldaccounts meer. Stel in `config.inc.php` uw eigen gebruikers in via `$auth['user']`.
  [GHSA-jvcm-rprf-v8w7](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-jvcm-rprf-v8w7)
- Voor [LDAP](../authentication/ldap.md)-aanmelding met een wachtwoord is standaard LDAPS of StartTLS vereist. Als StartTLS mislukt, wordt de verbinding altijd geweigerd.
  [GHSA-hrcp-5jwx-32hx](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-hrcp-5jwx-32hx) · [GHSA-xggv-4m88-cf5m](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-xggv-4m88-cf5m)
- [POP3](../authentication/external.md#pop3) met USER/PASS vereist standaard een versleutelde verbinding.
  [GHSA-956r-34r9-jw6q](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-956r-34r9-jw6q) · [GHSA-42hc-9jg8-4w97](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42hc-9jg8-4w97)
- [SMTP](../admin-guide/email.md) met authenticatie vereist standaard TLS. Als `$smtp_settings['secure']` leeg is, wordt STARTTLS gebruikt.
  [GHSA-4f28-36q2-hxv8](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-4f28-36q2-hxv8)
- Verwijder oude kopieën van `checklang.php` uit de webmap. Voer [`check_language.php`](../admin-guide/text-and-translations.md) uit op een testkopie. Alleen beheerders die in `$auth['check_language_users']` staan, hebben toegang.
  [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)
- Docker · `MRBS_CHECK_LANGUAGE_USERS` → `$auth['check_language_users']`
- Boekingslimieten, aantallen deelnemers en wachtwoordherstel gebruiken nu MessageFormatter. Oude `sprintf`-patronen in `$vocab_override` werken nog, maar geven bij benoemde waarden een waarschuwing over verouderde syntaxis.
- Bewaar `$db_login` en `$db_password` in een bestand buiten de webroot. Laad het in [`config.inc.php`](../admin-guide/config-file.md) via een absoluut pad.
- Guzzle 7.19.1 · Promises 2.6.2 · PSR-7 2.13.8

## [1.13.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.3) · 2026-12-12

- Bij agenda-import codeert MRBS de bestandsnamen vóór weergave om XSS te voorkomen. [GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp)
- Een databasetransactie voorkomt dat gelijktijdige aanvragen dezelfde ruimte op hetzelfde tijdstip dubbel boeken.
- Het formulier controleert de maximale duur opnieuw als het reserveringstype verandert. Stel uitzonderingen voor tijden en perioden apart in.
- Met PostgreSQL kunt u ruimtes weer hernoemen. Foutmeldingen voor gebieden tonen speciale tekens correct. [#4097](https://github.com/meeting-room-booking-system/mrbs-code/issues/4097)
- PHPMailer 7.5.0 · DataTables 3.1.6 · Buttons 4.1.4

## [1.13.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.2) · 2026-11-28

- NetWare (`nw`) · [GHSA-r36v-wm3p-29q6](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r36v-wm3p-29q6)
- POP3 · [GHSA-r4hh-fv49-vh6c](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r4hh-fv49-vh6c)
- Geef argumenten met spaties bij `ext` en `nw` als array door. Tekenreeksen worden op witruimte gesplitst, ook tussen aanhalingstekens.
- Verwijder `$clipped`. De maandweergave gebruikt nog steeds `$clipped_month`.

## [1.13.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.1) · 2026-11-21

- MessageFormatter · [Behoud vervangingsmarkeringen](../admin-guide/text-and-translations.md)
- [`$auth['session_php']['use_internal_php_handler']`](../admin-guide/config-file.md)

## [1.13.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.0) · 2026-11-12

- Bij `db` vereist wachtwoordherstel de volledige openbare URL in `$url_base`, inclusief protocol, host en pad. Anders verdwijnt de link en gaan aanvragen terug naar de aanmeldpagina. [GHSA-73cv-hx7f-9v27](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-73cv-hx7f-9v27)
- Bij CSV-export komt er een apostrof voor tekst die begint met `=`, `+`, `-`, `@`, `TAB`, `CR`. Getallen blijven ongewijzigd. [GHSA-9rvp-v4ff-wpwr](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-9rvp-v4ff-wpwr)
- Alleen reserveringsbeheerders kunnen om meer informatie vragen. Gewone gebruikers kunnen alleen herinneringen voor eigen reserveringen sturen. [GHSA-rgxh-mqpj-353h](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rgxh-mqpj-353h)
- LDAP · `ldap_escape()` · [GHSA-r543-f38c-cq6v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r543-f38c-cq6v)

## [1.12.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.12.3) · 2026-11-07

- `ext` · [GHSA-m25x-gcj8-36f9](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-m25x-gcj8-36f9)
- XSS · [GHSA-5wqw-q7gh-j65v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-5wqw-q7gh-j65v)
- [`$auth['db']['unique_email']`](../authentication/database.md)
- [`$auth['session_php']['user_refresh_interval']`](../admin-guide/config-file.md)
