# Configuration

MRBS charge les valeurs par défaut puis applique les adaptations locales.

## Fichiers de configuration

| Fichier | Rôle | Modifier directement ? |
| --- | --- | --- |
| `config.inc.php` | Réglages locaux et secrets | Oui |
| `config.inc.php-sample` | Modèle initial | Le copier |
| `systemdefaults.inc.php` | Valeurs système documentées | Non |
| `areadefaults.inc.php` | Valeurs des nouvelles zones | Non |

Copier dans `config.inc.php` uniquement les affectations à modifier :

```php
// Copié depuis systemdefaults.inc.php et adapté à ce site.
$default_view = "week";
```

!!! danger

    `config.inc.php` peut contenir les accès à la base, au courrier ou au
    fournisseur d’identité. Ne jamais publier une configuration de production.

## Configuration minimale

Une nouvelle installation exige normalement :

```php
$timezone = "Europe/Paris";
$url_base = "https://example.org/mrbs";
$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = "mrbs_";
```

Enregistrer `$db_login` et `$db_password` dans un fichier hors de la racine web.
L’inclure dans [`config.inc.php`](../getting-started/installation.md) avec un
chemin absolu.

[Réinitialisation du mot de passe](../authentication/database.md) · `db` / `$url_base`

## Valeurs système et de zone

Les valeurs de `areadefaults.inc.php` initialisent les nouvelles zones. Les
zones existantes se configurent via **Salles**.

## Organiser les adaptations

Regrouper les réglages associés :

```php
/******************
 * Authentification
 ******************/
$auth["type"] = "db";
$auth["session"] = "php";

/************
 * Courrier
 ************/
$mail_settings['admin_backend'] = 'smtp';
$smtp_settings['host'] = 'mail.example.org';
```

Expliquer les choix non évidents. Ne pas copier tout le fichier de valeurs,
ce qui compliquerait les mises à niveau.

## Appliquer en sécurité

1. Sauvegarder `config.inc.php`.
2. Modifier un groupe cohérent.
3. Exécuter `php -l config.inc.php`.
4. Tester comme administrateur, utilisateur et visiteur déconnecté.
5. Retirer les secrets des journaux, captures et rapports.

Consultez aussi le chapitre
[`config.inc.php` en détail](config-file.md) et la
[référence](../reference/configuration.md).
