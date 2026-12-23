# 8. Cross-cutting concepts

## Configuration

Configuration is layered:

1. system defaults;
2. new-area defaults;
3. installation `config.inc.php`;
4. optional site-specific configuration; and
5. database values for existing areas and rooms.

Internal configuration validates combinations and maps selected legacy
variables to current equivalents.
The [installation example](../getting-started/installation.md) loads database
credentials from a file outside the web root using an absolute path.

In [multisite mode](../operations/multisite.md), `site_config.inc` validates
the selected directory name before loading `sites/<site>/config.inc.php`.
Invalid names and unreadable site configurations produce HTTP 403.

## Identity and authorization

Session and authentication are separate strategies. Page-level authorization
establishes a minimum access level, while booking and resource workflows apply
ownership, administrator, privacy, and policy rules.

For the optional `cookie` scheme, `SessionCookie` reads a configured signing
key or retrieves `session_cookie_secret` from the `variables` table, creating
it on first use. `SessionHandlerCookie` checks the signature, the session's
own expiry time and, by default, the client IP address. The signed cookie
contains unencrypted session data.

The user editor checks the target account's stored level before displaying
the edit form and again before updating the account. A user administrator
cannot edit an account above their own level.

The approval handler checks the booking's room and creator on the server.
Booking administrators may request more information. A non-administrator
can send an approval reminder only for a booking they created.

The `config` backend starts with an empty user list. LDAP password binds
require LDAPS or StartTLS by default. A failed StartTLS negotiation stops the
connection even if the site permits unencrypted binds. By default, the POP3
backend checks for an encrypted stream before sending USER/PASS.
See the [upgrade guide](../operations/upgrading.md) for the relevant settings.

## Persistence and transactions

The MySQL adapter sets the isolation level before starting the transaction.
PostgreSQL sets it inside the new transaction. Both use `READ COMMITTED`
and lock the affected room rows with `SELECT … FOR UPDATE` before checking
availability. Table names include an installation-defined prefix.

The central entities are:

```mermaid
erDiagram
  AREA ||--o{ ROOM : contains
  ROOM ||--o{ ENTRY : hosts
  ROOM ||--o{ REPEAT : hosts
  REPEAT o|--o{ ENTRY : generates
  ENTRY ||--o{ PARTICIPANT : has
  USER ||--o{ ENTRY : creates
```

`variables`, `zoneinfo`, and `sessions` support schema state, timezone data,
and optional session persistence.

## Time and recurrence

MRBS stores and compares instants while displaying dates and times according to
room, area, and locale context. Daylight-saving transitions and recurring rules
make timezone selection an integrity concern, not only presentation.

## Internationalisation

Language catalogues supply user-facing vocabulary. `MRBS\Language` and
`MRBS\Intl` encapsulate locale selection, formatting, collation, and fallbacks
when optional PHP extensions are unavailable.
MessageFormatter patterns cover booking limits, durations, pending bookings,
registration counts, password resets and calendar import messages. The fallback
supports ICU apostrophe quoting and distinguishes `one` from `other` for
cardinal plurals. Test [local overrides](../admin-guide/text-and-translations.md)
with named arguments and the plural forms of each deployed locale.

The language checker requires both administrator privileges and membership
in `$auth['check_language_users']`. The list is empty by default. A dry run
reports proposed file changes without writing to the language directory.

## Error handling and logging

Central error infrastructure maps PHP and application failures to browser-safe
responses and server logs. Integration debug modes are opt-in because they can
expose sensitive context.
With `$auth['log_credentials'] = false`, the error handler masks nonempty
`username`, `password`, `password0`, `password1`, `kiosk_password` and `key`
fields in logged GET and POST data. Web server access logs are separate.

## Mail

Application workflows enqueue messages and the queue flushes during request
shutdown. Backend selection, recipients, privacy of message detail, and
transport security are configuration concerns.
With SMTP authentication enabled, the mailer defaults to STARTTLS when
`$smtp_settings['secure']` is empty. If the server cannot negotiate STARTTLS,
the mailer stops before sending credentials.

## Security

MRBS validates and escapes input according to where it will be used.

- Database queries use parameters and database abstractions.
- HTML and JavaScript output use context-specific escaping.
- Local redirects reject ambiguous paths and check the destination against
  the base URL.
- Calendar imports check MIME types on the server and escape file names,
  progress messages, booking policy errors and upload limits for HTML.
- The DataTables print view escapes editable content.
- CSV exports prefix formula-like text with an apostrophe.
- Password reset links use a configured absolute base URL.
- LDAP filters and distinguished names use separate escaping rules.
- External authentication programs receive separate arguments.

For a [calendar import by URL](../operations/upgrading.md#calendar-url),
MRBS accepts only HTTP and HTTPS and rejects the host if any resolved address
is non-public. `open_remote_url()` connects directly to a validated IP address
and retains the original host for the HTTP Host header and TLS peer verification.
The importer accepts a 2xx response and does not follow redirects.

## Backward compatibility

Configuration and schema upgrade code preserve long-lived installations.
Compatibility behavior should have an explicit removal condition to prevent
permanent accumulation.
