# Installation

An MRBS installation has three parts: application files, database tables, and
site configuration.

## 1. Install the application files

Download the MRBS 1.14.2 release and unpack it outside the web root. Publish
the contents of its `web/` directory at the URL where MRBS should be available.

For example:

```console
curl -fL https://github.com/meeting-room-booking-system/mrbs-code/archive/refs/tags/v1.14.2.tar.gz -o mrbs-1.14.2.tar.gz
tar -xzf mrbs-1.14.2.tar.gz
cd mrbs-code-1.14.2
cp -R web /var/www/mrbs
```

Configure the web server so that `/var/www/mrbs` is the application document
root or is exposed as a dedicated path.

!!! warning "Publish only the application directory"

    The release contains database scripts and project files outside `web/`.
    They do not need to be publicly accessible.

## 2. Create the database

=== "MySQL or MariaDB"

    Create the database, then load the schema supplied with the release:

    ```console
    mysqladmin create mrbs
    mysql mrbs < tables.my.sql
    ```

=== "PostgreSQL"

    Create a UTF-8 database and load the PostgreSQL schema:

    ```console
    createdb -E UTF8 -T template0 mrbs
    psql -a -f tables.pg.sql mrbs
    ```

    Review `grant.pg.sql` if the runtime database account needs explicit
    permissions.

The schema scripts use the `mrbs_` table prefix. If you change
`$db_tbl_prefix`, apply the same prefix consistently to the schema.

## 3. Create the configuration

Copy the sample file:

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Edit `config.inc.php` and set at least the timezone and database connection:

```php
$timezone = "Europe/Berlin";

$url_base = "https://rooms.example.org";
$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = "mrbs_";
```

Store `$db_login` and `$db_password` in a file outside the web root. Load it from
`config.inc.php` using an absolute path.

`/etc/mrbs/database-secrets.php`

```php
<?php
$db_login = "mrbs";
$db_password = "replace-this-password";
```

For PostgreSQL, use:

```php
$dbsys = "pgsql";
```

Grant read access to both files only to the web server account and trusted
administrators.

With `db`, password reset requires the full public URL in `$url_base`, including
scheme, host and installation path. Otherwise the login form hides the link and
reset requests return to login.

## 4. Open MRBS

Visit the configured URL, for example:

```text
https://rooms.example.org/
```

With the default `db` authentication method, MRBS prompts you to create the
first administrator. Continue with [First setup](first-setup.md).

## Configuration ownership

Do not edit `systemdefaults.inc.php` or `areadefaults.inc.php`. Copy only the
settings you need to override into `config.inc.php`.

This separation matters during upgrades:

- `systemdefaults.inc.php` contains application defaults;
- `areadefaults.inc.php` contains defaults for newly created areas;
- `config.inc.php` contains your installation-specific overrides.
