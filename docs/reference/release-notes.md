# MRBS 1.14.2 release notes

[Upgrading](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

## [1.14.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.2) · 2026-12-23

- [Cookie sessions](../operations/upgrading.md#cookie-upgrade) · MRBS ignores
  the old, publicly known signing secret and binds cookie sessions to the client
  IP address by default.
- Each cookie session keeps its own expiry time. Saving a session no longer adds
  rows to `variables`.
- [Multisite](../operations/multisite.md) · Use a single directory name for
  `site`. MRBS returns HTTP 403 for `.`, `..` or names containing `/`, `\` or a
  null byte.
- [`$auth['log_credentials']`](../operations/security.md#credentials) · By
  default, MRBS masks usernames, passwords, password reset keys and report keys
  when it logs GET and POST data.

## [1.14.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.1) · 2026-12-23

- [Import a calendar by URL](../operations/upgrading.md#calendar-url) · Use the
  final HTTP or HTTPS URL. The host must resolve only to public IP addresses and
  the web server must be able to reach it directly. MRBS does not follow
  redirects.
- MRBS blocks redirects to other sites through crafted login links.
- User administrators cannot edit accounts with a higher access level than their
  own.
- MRBS checks permission to edit the original booking before sending any details
  by email. It discards queued notifications if the edit is rolled back.
- [`$vocab_override`](../admin-guide/text-and-translations.md#calendar-messages)
  · Calendar import messages for new areas, rooms and event counts now use
  MessageFormatter. ICU apostrophe syntax also works without `intl`.

## [1.14.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.0) · 2026-12-20

- This release fixes XSS in calendar import messages and in the DataTables print
  view.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)
- [`config`](../authentication/index.md) no longer includes sample accounts.
  Define your own users in `$auth['user']` in `config.inc.php`.
  [GHSA-jvcm-rprf-v8w7](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-jvcm-rprf-v8w7)
- [LDAP](../authentication/ldap.md) password binds now require LDAPS or StartTLS
  by default. If StartTLS fails, the connection is always rejected.
  [GHSA-hrcp-5jwx-32hx](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-hrcp-5jwx-32hx) · [GHSA-xggv-4m88-cf5m](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-xggv-4m88-cf5m)
- [POP3](../authentication/external.md#pop3) USER/PASS now requires an encrypted
  connection by default.
  [GHSA-956r-34r9-jw6q](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-956r-34r9-jw6q) · [GHSA-42hc-9jg8-4w97](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42hc-9jg8-4w97)
- Authenticated [SMTP](../admin-guide/email.md) requires TLS by default. An empty
  `$smtp_settings['secure']` selects STARTTLS.
  [GHSA-4f28-36q2-hxv8](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-4f28-36q2-hxv8)
- Remove any old copy of `checklang.php` from the web directory. Run
  [`check_language.php`](../admin-guide/text-and-translations.md) on a test copy.
  Only administrators listed in `$auth['check_language_users']` can use it.
  [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)
- Docker · `MRBS_CHECK_LANGUAGE_USERS` → `$auth['check_language_users']`
- Booking limits, registration counts and password resets now use
  MessageFormatter. In `$vocab_override`, legacy `sprintf` patterns still work but
  trigger a deprecation warning when passed named values.
- Store `$db_login` and `$db_password` in a file outside the web root. Load it
  from [`config.inc.php`](../admin-guide/config-file.md) using an absolute path.
- Guzzle 7.19.1 · Promises 2.6.2 · PSR-7 2.13.8

## [1.13.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.3) · 2026-12-12

- MRBS now escapes calendar import file names before displaying them to prevent
  cross-site scripting (XSS).
  [GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp)
- A database transaction now prevents simultaneous requests from booking the same
  room twice for the same time.
- The booking form rechecks the maximum duration when the type changes and honours
  exemptions for the selected type.
- Renaming a room works again on PostgreSQL. Area errors display special characters
  correctly.
  [#4097](https://github.com/meeting-room-booking-system/mrbs-code/issues/4097)
- PHPMailer 7.5.0 · DataTables 3.1.6 · Buttons 4.1.4
- Maximum-duration messages now use locale-specific plural forms. Table translations
  follow BCP 47. The installation and authentication guides and release history are
  now Markdown files.

## [1.13.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.2) · 2026-11-28

- NetWare (`nw`) · The external program receives the username as one argument.
  [GHSA-r36v-wm3p-29q6](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r36v-wm3p-29q6)
- POP3 · The client checks the greeting after reconnecting and rejects line breaks
  in credentials.
  [GHSA-r4hh-fv49-vh6c](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r4hh-fv49-vh6c)
- For `ext` and `nw`, use an array for arguments containing spaces. Strings are
  split on whitespace and shell quoting has no effect.
- Remove `$clipped`. The monthly view still uses `$clipped_month`.
- Reminding an administrator about one occurrence updates the reminder time for the
  series and all its entries. Returning from a conflict restores the form even with
  a missing mandatory field in the schema.

## [1.13.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.1) · 2026-11-21

- Durations and pending bookings now use MessageFormatter.
  [Preserve substitution markers](../admin-guide/text-and-translations.md)
- [`$auth['session_php']['use_internal_php_handler']`](../admin-guide/config-file.md)
  can select the built-in session handler. The database handler remains the default
  where supported.
- Report search, pagination and bulk deletion work again. The kiosk QR code uses the
  correct path. Copying email addresses from the user list removes duplicates.

## [1.13.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.0) · 2026-11-12

- With `db`, password reset requires the full public URL in `$url_base`, including
  scheme, host and installation path. Otherwise the login form hides the link and
  reset requests return to login.
  [GHSA-73cv-hx7f-9v27](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-73cv-hx7f-9v27)
- CSV exports prefix text starting with `=`, `+`, `-`, `@`, `TAB`, `CR` with an
  apostrophe. Numeric values stay unchanged. Check any downstream imports.
  [GHSA-9rvp-v4ff-wpwr](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-9rvp-v4ff-wpwr)
- Only booking administrators can request more information. Ordinary users can
  remind administrators about their own bookings only.
  [GHSA-rgxh-mqpj-353h](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rgxh-mqpj-353h)
- LDAP · Filter values and distinguished names are escaped separately with
  `ldap_escape()`.
  [GHSA-r543-f38c-cq6v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r543-f38c-cq6v)

## [1.12.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.12.3) · 2026-11-07

- `ext` runs with separate arguments. On Windows check the minimum version for your
  branch.
  [GHSA-m25x-gcj8-36f9](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-m25x-gcj8-36f9)
- XSS · Unknown translation tags are escaped before display.
  [GHSA-5wqw-q7gh-j65v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-5wqw-q7gh-j65v)
- [`$auth['db']['unique_email']`](../authentication/database.md) can enforce
  distinct email addresses.
- [`$auth['session_php']['user_refresh_interval']`](../admin-guide/config-file.md)
  controls profile refresh. Changes in access level renew the session ID.