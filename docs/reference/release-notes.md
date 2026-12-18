# MRBS 1.13.3 release notes

[Upgrading](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/UPGRADE.md)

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