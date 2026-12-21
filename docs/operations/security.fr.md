# Sécurité

La sécurité dépend du serveur web, de PHP, de la base, de la configuration MRBS
et du fournisseur d’identité.

## Maintenir les logiciels

Cette version corrige des failles XSS dans les messages d’importation de
calendriers et dans la vue d’impression de DataTables.

[GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)

!!! warning

    Supprimer toute ancienne copie de `checklang.php` du répertoire web.
    [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)

[1.13.x → 1.14.0](upgrading.md) · [Notes de version MRBS 1.14.0](../reference/release-notes.md) · [`SECURITY.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.0/SECURITY.md)

Maintenir PHP, base, serveur web et système dans leurs cycles de support.

## Protéger configuration et transport

- Servir MRBS en HTTPS.
- Restreindre l’accès à `config.inc.php`.
- Garder les identifiants base, SMTP, LDAP et API hors du dépôt.
- Vérifier pairs et noms d’hôte TLS.
- Renouveler les secrets après une exposition supposée.

## Droits de base

Employer un compte d’exécution dédié avec les seuls droits nécessaires. Si
possible, utiliser un autre compte pour les changements de schéma.

Les sauvegardes contiennent réservations et utilisateurs et exigent la même
protection que la production.

## Accès public

Contrôler explicitement la vue déconnectée :

- détails des réservations ;
- réservations privées ;
- recherche et rapports publics ;
- kiosque ;
- exports de calendrier ;
- noms des inscrits.

Utiliser `$auth['deny_public_access']` si toute consultation exige une session.

## Fichiers d’installation

Ne pas exposer outils de test, scripts SQL, sauvegardes, journaux ou copies de
configuration. `testdata.php` est réservé aux tests et ne doit pas être public.

## Journalisation

Journaliser les erreurs sans identifiants ni contenu privé. Garder désactivée
la journalisation des identifiants :

```php
$auth['log_credentials'] = false;
```

## Contrôle régulier

Examiner régulièrement :

- comptes administrateur ;
- contacts de zones et salles ;
- clés de rapports publics ;
- secrets du fournisseur d’identité ;
- restauration des sauvegardes ;
- dépendances et versions ;
- journaux web et applicatifs.
