# 6. Runtime view

## Scenario 1: bootstrap a normal request

```mermaid
sequenceDiagram
  participant B as Browser
  participant P as Page controller
  participant D as defaultincludes.inc
  participant S as Session
  participant L as Language
  participant DB as Database
  participant U as Upgrade logic

  B->>P: HTTP request
  P->>D: require
  D->>D: load autoloader and defaults
  D->>D: load config.inc.php and site config
  D->>S: initialize selected session
  D->>L: initialize locale and catalogues
  D->>DB: initialize database adapter
  D->>U: check schema version
  D-->>P: standard request context
  P-->>B: rendered response
```

The order matters. Session initialization happens before error infrastructure
to reduce interface-version conflicts with third-party systems such as Joomla.

## Scenario 2: create a booking

```mermaid
sequenceDiagram
  participant U as User
  participant F as edit_entry.php
  participant H as edit_entry_handler.php
  participant A as Authorization/policy
  participant Q as Booking persistence
  participant DB as Database
  participant M as MailQueue

  U->>F: Open booking form
  F->>A: Check access and available slot
  F-->>U: Form and policy constraints
  U->>H: Submit booking
  H->>A: Validate identity and input
  H->>DB: Begin READ COMMITTED transaction
  H->>DB: Lock room rows in ascending ID order
  H->>Q: mrbsMakeBookings
  Q->>DB: Check policy and conflicts under lock
  alt booking accepted
    Q->>DB: Write entry or series
    opt notifications enabled
      Q->>M: Queue notifications
    end
    H->>DB: Commit
    H-->>U: Redirect to calendar or entry
    M->>M: Flush during shutdown
  else conflict on a single booking
    H->>DB: End transaction without inserting a booking
    H-->>U: Show conflict and return to form
  end
```

Opening the form does not reserve the room. A second writer waits for the
first transaction to finish, then sees the committed bookings when checking
availability. The editor locks both the old and new rooms for a move. If
deleting the original entry fails, the transaction rolls back the replacement.
See [BookingLocks.php](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/web/lib/MRBS/BookingLocks.php).

## Scenario 3: authenticate

```mermaid
sequenceDiagram
  participant P as Protected page
  participant S as Session adapter
  participant A as Auth adapter
  participant I as Identity source

  P->>S: getCurrentUser()
  alt no current identity
    P->>S: request authentication
    S->>A: validate credentials or initiate SSO
    A->>I: backend-specific verification
    I-->>A: identity and attributes
    A-->>S: MRBS user
    S-->>P: authenticated identity
  else existing session
    opt PHP profile refresh due
      S->>A: getUserFresh(username)
      A-->>S: Updated user or null
      S->>S: Regenerate ID if access level changed or user disappeared
    end
    S-->>P: current identity
  end
  P->>P: compare access level and resource rules
```

## Scenario 4: schema upgrade

During bootstrap, upgrade logic compares the stored schema version with the
application's expected version. If migration is necessary, an administrator
may supply a database account able to alter the schema. Upgrade steps modify
tables and record the new version before ordinary operation continues.
The stock 1.12.2 and 1.13.3 schemas both use `db_version = 82` and
`local_db_version = 1`. Sites with custom migrations should also check their
local version before deployment.
