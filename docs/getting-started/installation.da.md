# Installation

En MRBS-installation består af tre dele: applikationsfiler, databasetabeller og konfiguration af webserveren.

## 1. Installer programfilerne

Download MRBS 1.12.2, og pak udgivelsen ud uden for webroden. Gør indholdet af mappen `web/` tilgængeligt på den URL, hvor MRBS skal kunne åbnes.

For eksempel:

```console
tar -xzf mrbs-1.12.2.tar.gz
cp -R mrbs-1.12.2/web /var/www/mrbs
```

Konfigurer webserveren, så `/var/www/mrbs` enten er applikationens dokumentrod eller udstilles på en særskilt sti.

!!! warning "Udgiv kun applikationsmappen"

    Udgivelsen indeholder databasescripts og projektfiler uden for `web/`. De må ikke være offentligt tilgængelige.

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

    Brug `grant.pg.sql`, hvis den databasekonto, som applikationen kører med, har brug for udtrykkelige tilladelser.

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

Da `config.inc.php` indeholder legitimationsoplysninger, bør kun webserverkontoen og betroede administratorer kunne læse filen.

## 4. Åbn MRBS

Besøg den konfigurerede URL, for eksempel:

```text
https://rooms.example.org/
```

Med standardmetoden `db` beder MRBS dig om at oprette den første administrator. Fortsæt med [Første opsætning](first-setup.md).

## Konfigurationsejerskab

Rediger ikke `systemdefaults.inc.php` eller `areadefaults.inc.php`. Kopier kun de indstillinger, du skal tilsidesætte, til `config.inc.php`.

Denne adskillelse har betydning under opgraderinger:

- `systemdefaults.inc.php` indeholder applikationsstandarder;
- `areadefaults.inc.php` indeholder standardindstillinger for nyoprettede områder;
- `config.inc.php` indeholder de værdier, der er ændret for din installation.
