# Architekturüberblick

Diese Architekturdokumentation folgt den zwölf Abschnitten von
[arc42](https://arc42.org/) und beschreibt **MRBS 1.14.2**.

Sie beschreibt das veröffentlichte System auf Grundlage des Quellcodes, der
Datenbankschemata und der mit dem Tag `v1.14.2` ausgelieferten Konfiguration.

## System auf einen Blick

MRBS ist eine serverseitig gerenderte PHP-Anwendung. Seitencontroller unter
`web/` verwenden einen gemeinsamen Bootstrap, Anwendungscode unter
`web/lib/MRBS/` und MySQL/MariaDB oder PostgreSQL zur Persistenz.

```mermaid
flowchart LR
  Browser[Webbrowser] -->|HTTPS| Web[MRBS-PHP-Anwendung]
  Web -->|PDO| DB[(MRBS-Datenbank)]
  Web -->|optional| IdP[Identitätsanbieter]
  Web -->|optional| Mail[Maildienst]
  Web -->|iCalendar| Kalender[Kalenderprogramme]
```

## arc42-Abschnitte

1. [Einführung und Ziele](01-introduction-and-goals.md)
2. [Randbedingungen](02-constraints.md)
3. [Kontext und Abgrenzung](03-context-and-scope.md)
4. [Lösungsstrategie](04-solution-strategy.md)
5. [Bausteinsicht](05-building-block-view.md)
6. [Laufzeitsicht](06-runtime-view.md)
7. [Verteilungssicht](07-deployment-view.md)
8. [Querschnittliche Konzepte](08-crosscutting-concepts.md)
9. [Architekturentscheidungen](09-architecture-decisions.md)
10. [Qualitätsanforderungen](10-quality-requirements.md)
11. [Risiken und technische Schulden](11-risks-and-technical-debt.md)
12. [Glossar](12-glossary.md)

## Nachweise und Pflege

Wichtige Quellen sind:

- `web/defaultincludes.inc` für die Reihenfolge des gemeinsamen Bootstraps;
- `web/lib/MRBS/` für die namensbasierten Anwendungskomponenten;
- `web/mrbs_auth.inc` für die Einbindung von Authentifizierung und
  Autorisierung;
- `tables.my.sql` und `tables.pg.sql` für die Persistenz;
- `systemdefaults.inc.php` und `areadefaults.inc.php` für die Konfiguration;
- [`AUTHENTICATION.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/AUTHENTICATION.md), [`INSTALL.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/INSTALL.md) und [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md) für die betrieblichen Vorgaben.

Bei Architekturänderungen ist der betroffene arc42-Abschnitt im selben
Änderungssatz zu aktualisieren. Bedeutende neue Entscheidungen gehören in den
Abschnitt für Architekturentscheidungen und nicht nur in die Beschreibung des
resultierenden Codes.
