# Vue d’ensemble de l’architecture

Cette documentation suit les douze sections
[arc42](https://arc42.org/) et décrit **MRBS 1.14.2**.

Elle présente le système publié à partir du code source, des schémas de base de
données et de la configuration fournie avec le tag `v1.14.2`.

## Le système en un coup d’œil

MRBS est une application PHP rendue côté serveur. Les contrôleurs dans `web/`
utilisent un démarrage commun, le code sous `web/lib/MRBS/` et une base
MySQL/MariaDB ou PostgreSQL.

```mermaid
flowchart LR
  Navigateur[Navigateur web] -->|HTTPS| Web[Application PHP MRBS]
  Web -->|PDO| DB[(Base MRBS)]
  Web -->|facultatif| IdP[Fournisseur d’identité]
  Web -->|facultatif| Mail[Service de messagerie]
  Web -->|iCalendar| Calendrier[Clients de calendrier]
```

## Sections arc42

1. [Introduction et objectifs](01-introduction-and-goals.md)
2. [Contraintes d’architecture](02-constraints.md)
3. [Contexte et périmètre](03-context-and-scope.md)
4. [Stratégie de solution](04-solution-strategy.md)
5. [Vue des blocs de construction](05-building-block-view.md)
6. [Vue d’exécution](06-runtime-view.md)
7. [Vue de déploiement](07-deployment-view.md)
8. [Concepts transversaux](08-crosscutting-concepts.md)
9. [Décisions d’architecture](09-architecture-decisions.md)
10. [Exigences de qualité](10-quality-requirements.md)
11. [Risques et dette technique](11-risks-and-technical-debt.md)
12. [Glossaire](12-glossary.md)

## Sources et maintenance

Les principales sources sont :

- `web/defaultincludes.inc` pour l’ordre du démarrage partagé ;
- `web/lib/MRBS/` pour les composants applicatifs avec espace de noms ;
- `web/mrbs_auth.inc` pour l’intégration de l’authentification et des
  autorisations ;
- `tables.my.sql` et `tables.pg.sql` pour la persistance ;
- `systemdefaults.inc.php` et `areadefaults.inc.php` pour la configuration ;
- [`AUTHENTICATION.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/AUTHENTICATION.md), [`INSTALL.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/INSTALL.md) et [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md) pour les objectifs opérationnels.

Lors d’une évolution de l’architecture, mettre à jour la section arc42
concernée dans le même changement. Consigner les nouvelles décisions
importantes dans la section dédiée, et pas seulement dans la description du
code résultant.
