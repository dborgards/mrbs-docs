# Installation

En MRBS-installation har tre dele: applikationsfiler, databasetabeller og webstedskonfiguration.

## 1. Installer programfilerne

Download udgivelsen MRBS 1.12.2 og pak den ud uden for webroden. Udgiv indholdet af dens `web/`-mappe på den URL, hvor MRBS skal være tilgængelig.

For eksempel:

```console
tar -xzf mrbs-1.12.2.tar.gz
cp -R mrbs-1.12.2/web /var/www/mrbs
```

Konfigurer webserveren, så `/var/www/mrbs` er applikationsdokumentets rod eller er eksponeret som en dedikeret sti.

!!! warning "Udgiv kun applikationsmappen"

    Udgivelsen indeholder databasescripts og projektfiler uden for `web/`. De behøver ikke at være offentligt tilgængelige.

## 2. Opret databasen

=== "MySQL eller MariaDB"

    Opret databasen, og indlæs derefter skemaet, der følger med udgivelsen:

    ```console
    mysqladmin create mrbs
    mysql mrbs < tables.my.sql
    ```

=== "PostgreSQL"

    Opret en UTF-8-database og indlæs PostgreSQL-skemaet:

    ```console
    createdb -E UTF8 -T template0 mrbs
    psql -a -f tables.pg.sql mrbs
    ```

    Gennemgå `grant.pg.sql`, hvis runtime-databasekontoen har brug for eksplicitte tilladelser.

Skemascripterne bruger tabelpræfikset `mrbs_`. Hvis du ændrer `$db_tbl_prefix`, skal du anvende det samme præfiks konsekvent på skemaet.

## 3. Opret konfigurationen

Kopiér eksempelfilen:

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Rediger `config.inc.php` og indstil som minimum tidszonen og databaseforbindelsen:

```php
$timezone = "Europe/Berlin";

$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
$db_login = "mrbs";
$db_password = "replace-this-password";
$db_tbl_prefix = "mrbs_";
```

For PostgreSQL, brug:

```php
$dbsys = "pgsql";
```

Hold `config.inc.php` kun læsbar af webserverkontoen og betroede administratorer, fordi den indeholder legitimationsoplysninger.

## 4. Åben MRBS

Besøg den konfigurerede URL, for eksempel:

```text
https://rooms.example.org/
```

Med standardgodkendelsesmetoden `db` beder MRBS dig om at oprette den første administrator. Fortsæt med [Første opsætning](first-setup.md).

## Konfigurationsejerskab

Rediger ikke `systemdefaults.inc.php` eller `areadefaults.inc.php`. Kopier kun de indstillinger, du skal tilsidesætte, til `config.inc.php`.

Denne adskillelse har betydning under opgraderinger:

- `systemdefaults.inc.php` indeholder applikationsstandarder;
- `areadefaults.inc.php` indeholder standardindstillinger for nyoprettede områder;
- `config.inc.php` indeholder dine installationsspecifikke tilsidesættelser.