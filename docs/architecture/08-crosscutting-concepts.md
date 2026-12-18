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

## Identity and authorization

Session and authentication are separate strategies. Page-level authorization
establishes a minimum access level, while booking and resource workflows apply
ownership, administrator, privacy, and policy rules.

The approval handler checks the booking's room and creator on the server.
Booking administrators may request more information. A non-administrator
can send an approval reminder only for a booking they created.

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
Duration and pending-booking messages use MessageFormatter patterns.
The fallback distinguishes only one from other. Test overrides in each
deployed locale, especially where ICU supports more plural forms.

## Error handling and logging

Central error infrastructure maps PHP and application failures to browser-safe
responses and server logs. Integration debug modes are opt-in because they can
expose sensitive context.

## Mail

Application workflows enqueue messages and the queue flushes during request
shutdown. Backend selection, recipients, privacy of message detail, and
transport security are configuration concerns.

## Security

Input must be validated for its target context:

- SQL through parameters and database abstractions;
- HTML and JavaScript through context-specific escaping;
- redirect targets through allowlisting and normalization;
- uploaded files through server-side MIME detection and HTML escaping of
  displayed names;
- CSV text through a leading apostrophe for formula-like prefixes;
- remote imports through destination restrictions;
- password reset links through a configured absolute base URL;
- LDAP filter values and distinguished names through context-specific escaping;
- external authentication through separate program arguments.

## Backward compatibility

Configuration and schema upgrade code preserve long-lived installations.
Compatibility behavior should have an explicit removal condition to prevent
permanent accumulation.
