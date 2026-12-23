# Architecture overview

This architecture documentation follows the twelve-section
[arc42](https://arc42.org/) structure and describes **MRBS 1.14.2**.

It is a descriptive view of the released system, derived from the source code,
database schemas, and configuration supplied with tag `v1.14.2`.

## System at a glance

MRBS is a server-rendered PHP application. Browser requests enter page
controllers in `web/`, pass through a shared bootstrap, use application and
domain code under `web/lib/MRBS/`, and persist bookings and configuration in
MySQL/MariaDB or PostgreSQL.

```mermaid
flowchart LR
  Browser[Web browser] -->|HTTPS| Web[MRBS PHP application]
  Web -->|PDO| DB[(MRBS database)]
  Web -->|optional| IdP[Identity provider]
  Web -->|optional| Mail[Mail service]
  Web -->|iCalendar| Calendar[Calendar clients]
```

## arc42 sections

1. [Introduction and goals](01-introduction-and-goals.md)
2. [Architecture constraints](02-constraints.md)
3. [Context and scope](03-context-and-scope.md)
4. [Solution strategy](04-solution-strategy.md)
5. [Building block view](05-building-block-view.md)
6. [Runtime view](06-runtime-view.md)
7. [Deployment view](07-deployment-view.md)
8. [Cross-cutting concepts](08-crosscutting-concepts.md)
9. [Architecture decisions](09-architecture-decisions.md)
10. [Quality requirements](10-quality-requirements.md)
11. [Risks and technical debt](11-risks-and-technical-debt.md)
12. [Glossary](12-glossary.md)

## Evidence and maintenance

Important source anchors include:

- `web/defaultincludes.inc` for request bootstrap order;
- `web/lib/MRBS/` for namespaced application components;
- `web/mrbs_auth.inc` for authentication and authorization integration;
- `tables.my.sql` and `tables.pg.sql` for persistence;
- `systemdefaults.inc.php` and `areadefaults.inc.php` for configuration;
- [`AUTHENTICATION.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/AUTHENTICATION.md), [`INSTALL.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/INSTALL.md), and [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md) for operational intent.

When architecture changes, update the affected arc42 section in the same
change. Record significant new decisions in the decision section rather than
only describing the resulting code.
