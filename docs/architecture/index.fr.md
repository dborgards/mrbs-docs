# Vue d’ensemble de l’architecture

Cette documentation suit les douze sections
[arc42](https://arc42.org/) et décrit **MRBS 1.12.2**.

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

Les sections couvrent les objectifs, contraintes, contexte, stratégie,
composants, scénarios d’exécution, déploiement, concepts transversaux,
décisions, qualités, risques et glossaire. Elles sont dérivées du code, des
schémas et de la configuration du tag `v1.12.2`.
