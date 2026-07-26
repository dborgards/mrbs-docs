# Architekturüberblick

Diese Architekturdokumentation folgt den zwölf Abschnitten von
[arc42](https://arc42.org/) und beschreibt **MRBS 1.12.2**.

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

Die Beschreibung wurde aus Quellcode, Datenbankschemata und Konfiguration des
Tags `v1.12.2` abgeleitet. Architekturänderungen sollten den betroffenen
Abschnitt im selben Änderungssatz aktualisieren.
