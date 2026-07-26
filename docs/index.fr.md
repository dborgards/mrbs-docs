---
hide:
  - navigation
  - toc
---

# Réserver des salles, sans registre papier

MRBS est une application web libre pour réserver des salles de réunion et
d’autres ressources partagées. Ce manuel concerne **MRBS 1.12.2**.

<div class="grid cards" markdown>

-   :material-rocket-launch-outline:{ .lg .middle } **Installer MRBS**

    ---

    Préparer PHP et la base de données, installer l’application et terminer la
    configuration initiale.

    [:octicons-arrow-right-24: Bien démarrer](getting-started/requirements.md)

-   :material-calendar-edit:{ .lg .middle } **Utiliser le calendrier**

    ---

    Trouver une salle, créer une réservation et gérer les récurrences.

    [:octicons-arrow-right-24: Guide utilisateur](user-guide/calendar.md)

-   :material-shield-account-outline:{ .lg .middle } **Administrer MRBS**

    ---

    Configurer les zones, salles, utilisateurs, méthodes d’authentification,
    e-mails et règles.

    [:octicons-arrow-right-24: Guide d’administration](admin-guide/areas-and-rooms.md)

-   :material-server-security:{ .lg .middle } **Exploiter en sécurité**

    ---

    Préparer les mises à niveau, sécuriser le déploiement et résoudre les
    problèmes.

    [:octicons-arrow-right-24: Exploitation](operations/security.md)

</div>

## Choisir son parcours

=== "Nouvelle installation"

    1. Vérifier les [prérequis](getting-started/requirements.md).
    2. Suivre l’[installation](getting-started/installation.md).
    3. Terminer la [configuration initiale](getting-started/first-setup.md).

=== "Installation existante"

    1. Lire le [guide de mise à niveau](operations/upgrading.md).
    2. Sauvegarder la base et la configuration.
    3. Consulter les [notes de version](reference/release-notes.md).

=== "Besoin de configurer"

    Commencer par la [vue de configuration](admin-guide/configuration.md), puis
    utiliser la [référence](reference/configuration.md).

!!! info "Manuel lié à une version"

    Ce manuel décrit MRBS 1.12.2. La branche de développement et les anciennes
    versions peuvent se comporter différemment.

## Fonctionnalités de MRBS

- Vues jour, semaine, mois et année
- Réservations récurrentes flexibles
- Prévention des conflits et règles configurables
- MySQL et PostgreSQL
- Plusieurs authentifications et niveaux d’accès
- E-mail, rapports et export de calendrier
- Plusieurs langues et configuration par zone

MRBS est distribué sous GNU GPL. Code, téléchargements et suivi sont disponibles
sur le [projet GitHub MRBS](https://github.com/meeting-room-booking-system/mrbs-code).
