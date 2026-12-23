# Upgrading

Plan an MRBS upgrade as an application and database change.

## Before the upgrade

1. Read the release notes for every version being crossed.
2. Back up the database and verify that it can be restored.
3. Back up `config.inc.php`, custom themes, site FAQ files, and other local
   changes.
4. Record the current PHP, database, authentication, and mail configuration.
5. Schedule a maintenance window for production systems.

!!! warning

    Do not overwrite the installation and assume local changes will survive.
    Compare your configuration with the new sample and reapply intentional
    overrides.

## 1.14.1 → 1.14.2 {#cookie-upgrade}

[MRBS 1.14.2 release notes](../reference/release-notes.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

[Cookie sessions](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

- If `$auth['session_cookie']['secret']` is empty, missing or still set to the
  old default, MRBS generates a random signing key on first use and saves it in
  the database. Users must sign in again after the key changes.
- `$auth['session_cookie']['include_ip']` now takes effect. By default (`true`),
  a change of IP address requires a new login. Set it to `false` only if
  frequent address changes disrupt access.

## 1.14.0 → 1.14.1 {#calendar-url}

**Import a calendar by URL**

Use the final HTTP or HTTPS URL. The host must resolve only to public IP
addresses and the web server must be able to reach it directly. MRBS does not
follow redirects.

For an intranet calendar or a private address, download the calendar and import
it as a file.

## 1.13.x → 1.14.0

- Remove any old copy of `checklang.php` from the web directory. Run
  [`check_language.php`](../admin-guide/text-and-translations.md) on a test copy.
  Only administrators listed in `$auth['check_language_users']` can use it.
- [`config`](../authentication/index.md) no longer includes sample accounts.
  Define your own users in `$auth['user']` in `config.inc.php`.
- [LDAP](../authentication/ldap.md) password binds now require LDAPS or StartTLS
  by default. If StartTLS fails, the connection is always rejected.
- [POP3](../authentication/external.md#pop3) USER/PASS now requires an encrypted
  connection by default.
- Authenticated [SMTP](../admin-guide/email.md) requires TLS by default. An empty
  `$smtp_settings['secure']` selects STARTTLS.

!!! warning

    Keep these exceptions disabled. Enabling them can expose passwords on the
    network.

    ```php
    $ldap_allow_insecure_auth = false;
    $pop3_allow_insecure_auth = false;
    $smtp_settings['allow_insecure_auth'] = false;
    ```

## 1.12.x → 1.13.x

With `db`, password reset requires the full public URL in `$url_base`, including
scheme, host and installation path. Otherwise the login form hides the link and
reset requests return to login.

```php
$url_base = "https://example.org/mrbs";
```

- For `ext` and `nw`, use an array for arguments containing spaces. Strings are
  split on whitespace and shell quoting has no effect.
- CSV exports prefix text starting with `=`, `+`, `-`, `@`, `TAB`, `CR` with an
  apostrophe. Numeric values stay unchanged. Check any downstream imports.
- Remove `$clipped`. The monthly view still uses `$clipped_month`.

[External program](../authentication/external.md) · [Search and reports](../user-guide/search-and-reports.md)

## Replace application files

Install the contents of `web/` in a new directory. Overwriting the old one can
leave obsolete files in place.

In particular:

- start from the new `config.inc.php-sample`;
- transfer required values from the old `config.inc.php`;
- reapply custom themes and FAQ content deliberately; and
- do not replace new defaults files with old copies.

## Database upgrade

The standard schema stays at version 82. Do not reload the installation scripts
over an existing database.

MRBS upgrades supported historical schemas automatically when the application
first runs. It may request database credentials with rights to alter tables.

Use a dedicated upgrade account if the normal runtime account cannot change
the schema.

## Verification

Test a reset email and check the host and path. In two sessions, try booking the
same room and time. Only one request should succeed.

For a move, test the original and destination rooms. Change the type of an
overlong booking from exempt to restricted and verify that the duration warning
returns.

After upgrading, test:

- login and logout;
- administrator access;
- day, week, and month views;
- create, edit, and delete;
- recurring bookings;
- approval and registration where enabled;
- search, reports, and export;
- email delivery; and
- background or integration paths such as LDAP, SAML, or CMS login.

Check the administrator **Help** page for the expected MRBS and schema versions.

## Rollback

A rollback requires both the previous application files and a compatible
database backup. Restoring only the files may leave the old application
connected to a newer schema.
