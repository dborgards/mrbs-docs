# Security

Security depends on the web server, PHP, database, MRBS configuration, and the
selected identity provider.

## Keep software current

- **1.14.2** · MRBS ignores the old, publicly known signing secret and binds
  cookie sessions to the client IP address by default.
- **1.14.1** · MRBS blocks redirects to other sites through crafted login links.
- **1.14.0** · This release fixes XSS in calendar import messages and in the
  DataTables print view.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)

!!! warning

    Remove any old copy of `checklang.php` from the web directory.
    [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)

[1.14.0 / 1.14.1 → 1.14.2](upgrading.md) · [MRBS 1.14.2 release notes](../reference/release-notes.md) · [`SECURITY.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/SECURITY.md)

Keep PHP, the database, web server, and operating system within supported
vendor lifecycles.

## Protect configuration and transport

- Serve MRBS over HTTPS.
- Restrict access to `config.inc.php`.
- Keep database, SMTP, LDAP, and API credentials out of source control.
- Verify TLS peers and hostnames.
- Rotate credentials after suspected exposure.

## Database privileges

Use a dedicated runtime database account. Grant only the privileges the
application requires. Use a separate schema-changing account for upgrades
where operationally practical.

Backups contain booking and user data and require the same protection as the
production database.

## Public access

Review signed-out behavior explicitly:

- booking detail visibility;
- private bookings;
- search and public reports;
- kiosk mode;
- calendar exports; and
- registration names.

Use `$auth['deny_public_access']` when all access should require a session.

## Installation files

Do not expose test utilities, SQL scripts, backups, logs, or configuration
copies through the web server. Files such as `testdata.php` are for testing and
must not remain publicly reachable.

## Logging

Log operational errors without credentials or private booking content.
Credential logging is disabled by default and should remain disabled:
{: #credentials }

```php
$auth['log_credentials'] = false;
```

By default, MRBS masks usernames, passwords, password reset keys and report keys
when it logs GET and POST data.

## Routine review

Regularly review:

- administrator accounts;
- area and room administrator contacts;
- public report keys;
- identity-provider secrets;
- backup restoration;
- dependency and release updates; and
- web and application logs for unexpected access.
