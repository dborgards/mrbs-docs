# Installation

En MRBS-installation består af tre dele: applikationsfiler, databasetabeller og konfiguration af webserveren.

## 1. Installer programfilerne

Download MRBS 1.14.2, og pak udgivelsen ud uden for webroden. Gør indholdet af mappen `web/` tilgængeligt på den URL, hvor MRBS skal kunne åbnes.

For eksempel:

```console
curl -fL https://github.com/meeting-room-booking-system/mrbs-code/archive/refs/tags/v1.14.2.tar.gz -o mrbs-1.14.2.tar.gz
tar -xzf mrbs-1.14.2.tar.gz
cd mrbs-code-1.14.2
cp -R web /var/www/mrbs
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

$url_base = "https://rooms.example.org";
$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = "mrbs_";
```

Gem `$db_login` og `$db_password` i en fil uden for webroden. Indlæs den i `config.inc.php` med en absolut sti.

`/etc/mrbs/database-secrets.php`

```php
<?php
$db_login = "mrbs";
$db_password = "replace-this-password";
```

For PostgreSQL, brug:

```php
$dbsys = "pgsql";
```

Giv kun webserverens konto og betroede administratorer læseadgang til begge filer.

Ved `db` kræver nulstilling af adgangskoder en fuld offentlig URL i `$url_base` med protokol, vært og sti. Ellers skjules linket, og anmodninger sendes tilbage til login.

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
