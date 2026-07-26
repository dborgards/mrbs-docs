# Configuration initiale

## Créer le premier administrateur

Avec l’authentification `db` par défaut, une installation vide demande la
création du premier compte administrateur. Utiliser ensuite un compte normal
distinct pour les réservations quotidiennes.
Avec un autre backend, définir d’abord les administrateurs. Voir
[Authentification](../authentication/index.md).

## Créer une zone

Une **zone** regroupe des salles partageant un fuseau horaire, des horaires ou
des règles de réservation.

1. Se connecter en tant qu’administrateur.
2. Ouvrir **Salles**.
3. Ajouter une zone.
4. Régler le fuseau, les horaires, la granularité et les règles.
5. Enregistrer.

Les réglages des zones existantes sont stockés dans la base. Modifier les
valeurs par défaut n’affecte que les nouvelles zones.

## Créer une salle

1. Ouvrir la zone dans **Salles**.
2. Ajouter une salle.
3. Donner un nom et une description clairs.
4. Ajouter les contacts nécessaires.
5. Enregistrer.

Une salle peut aussi représenter véhicule, équipement, bureau ou espace de cours.

## Créer une réservation de test

Vérifier fuseau et salle, rejet d’un chevauchement, modification par le
créateur, gestion administrative et notifications. Supprimer ensuite le test.

## Examiner l’installation

Dans **Aide**, contrôler version 1.12.2, base, authentification, session, heure,
fuseau des salles et extensions PHP.

Lire ensuite :

- [Sécurité](../operations/security.md)
- [Utilisateurs et autorisations](../admin-guide/users-and-permissions.md)
- [Règles de réservation](../admin-guide/booking-policies.md)
- [Notifications par e-mail](../admin-guide/email.md)
