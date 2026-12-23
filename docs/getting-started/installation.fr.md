# Installation

Une installation MRBS comprend les fichiers de l’application, les tables de
base de données et la configuration locale.

## 1. Installer les fichiers

Décompresser MRBS 1.14.2 hors de la racine web et ne publier que le contenu du
dossier `web/` :

```console
curl -fL https://github.com/meeting-room-booking-system/mrbs-code/archive/refs/tags/v1.14.2.tar.gz -o mrbs-1.14.2.tar.gz
tar -xzf mrbs-1.14.2.tar.gz
cd mrbs-code-1.14.2
cp -R web /var/www/mrbs
```

!!! warning "Publier uniquement l’application"

    Les scripts de base, tests et fichiers de projet hors de `web/` ne doivent
    pas être accessibles publiquement.

## 2. Créer la base

=== "MySQL ou MariaDB"

    ```console
    mysqladmin create mrbs
    mysql mrbs < tables.my.sql
    ```

=== "PostgreSQL"

    ```console
    createdb -E UTF8 -T template0 mrbs
    psql -a -f tables.pg.sql mrbs
    ```

    Examiner `grant.pg.sql` si le compte d’exécution exige des droits explicites.

Les scripts utilisent par défaut le préfixe `mrbs_`. Si `$db_tbl_prefix` est
modifié, appliquer le même préfixe de façon cohérente au schéma.

## 3. Créer la configuration

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Configurer au minimum le fuseau horaire et la base :

```php
$timezone = "Europe/Paris";
$url_base = "https://salles.example.org";
$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = "mrbs_";
```

Enregistrer `$db_login` et `$db_password` dans un fichier hors de la racine web.
L’inclure dans `config.inc.php` avec un chemin absolu.

`/etc/mrbs/database-secrets.php`

```php
<?php
$db_login = "mrbs";
$db_password = "remplacer-ce-mot-de-passe";
```

Pour PostgreSQL, utiliser :

```php
$dbsys = "pgsql";
```

Réserver la lecture des deux fichiers au compte du serveur web et aux
administrateurs de confiance.

Avec `db`, la réinitialisation du mot de passe exige une URL publique complète
dans `$url_base`, avec protocole, hôte et chemin d’installation. Sinon le lien
disparaît et toute demande renvoie à la page de connexion.

## 4. Ouvrir MRBS

Visiter l’URL configurée, par exemple :

```text
https://salles.example.org/
```

Avec `db`, MRBS demande le premier administrateur.
Continuer avec la [configuration initiale](first-setup.md).

## Responsabilité des fichiers

Ne pas modifier `systemdefaults.inc.php` ni `areadefaults.inc.php`. Copier les
valeurs à personnaliser dans `config.inc.php`.

- `systemdefaults.inc.php` contient les valeurs applicatives ;
- `areadefaults.inc.php` celles des nouvelles zones ;
- `config.inc.php` les substitutions du site.
