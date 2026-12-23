# Troubleshooting

Start with the symptom, then verify the relevant layer without exposing
credentials.

## Blank page or server error

1. Check the web-server and PHP error logs.
2. Confirm the PHP version meets the requirement.
3. Check PHP syntax:

   ```console
   php -l config.inc.php
   ```

4. Verify file permissions and PHP's include path.
5. Confirm required extensions are loaded.

## Database connection fails

Check `$dbsys`, host, port, database name, username, password, and table prefix.
Confirm the matching PDO driver is installed and test network or socket access
from the application host.

Do not paste production credentials into an issue.

## Login fails

Determine whether the failure is in session handling or credential
verification. Then check:

- the configured `$auth["session"]` and `$auth["type"]`;
- identity-provider availability and TLS;
- user filters, roles, groups, or attributes;
- disabled or expired accounts; and
- PHP extensions required by the backend.

Keep a separate recovery procedure for administrator access.

### [Cookie sessions](../admin-guide/config-file.md#session-cookie)

`$auth['session_cookie']['include_ip']` now takes effect. By default (`true`), a
change of IP address requires a new login. Set it to `false` only if frequent
address changes disrupt access.

### [Password reset](../authentication/database.md)

With `db`, password reset requires the full public URL in `$url_base`, including
scheme, host and installation path. Otherwise the login form hides the link and
reset requests return to login.

```php
$url_base = "https://example.org/mrbs";
```

## Import a calendar by URL

Use the final HTTP or HTTPS URL. The host must resolve only to public IP
addresses and the web server must be able to reach it directly. MRBS does not
follow redirects.

For an intranet calendar or a private address, download the calendar and import
it as a file.

## Times are wrong

Verify the room's timezone, area timezone, global `$timezone`, PHP timezone,
and daylight-saving transition. Use the timezone of the rooms, not necessarily
the server or administrator.

## Email does not arrive

Verify the enabled event and recipient role, then check sender address, backend,
SMTP transport, authentication, TLS, and mail-server logs. Test create, change,
and delete separately.

## A configuration change has no effect

Common causes include:

- editing a defaults file instead of `config.inc.php`;
- changing area defaults when the existing area has database settings;
- editing a different deployment or site in multisite mode;
- PHP opcode caching; and
- a later configuration assignment overriding the earlier one.

## Collect useful diagnostics

Record the MRBS version, PHP version, database type, relevant extension list,
exact error, affected page, and minimal reproduction. Redact credentials,
session identifiers, email addresses, and private booking data.
