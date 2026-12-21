# Installatie

Een MRBS-installatie bestaat uit drie onderdelen: applicatiebestanden, databasetabellen en de configuratie van de site.

## 1. Installeer de applicatiebestanden

Download de release MRBS 1.14.0 en pak deze uit buiten de webroot. Publiceer de inhoud van de map `web/` op de URL waar MRBS beschikbaar zou moeten zijn.

Bijvoorbeeld:

```console
curl -fL https://github.com/meeting-room-booking-system/mrbs-code/archive/refs/tags/v1.14.0.tar.gz -o mrbs-1.14.0.tar.gz
tar -xzf mrbs-1.14.0.tar.gz
cd mrbs-code-1.14.0
cp -R web /var/www/mrbs
```

Configureer de webserver zo dat `/var/www/mrbs` de hoofdmap van het toepassingsdocument is of wordt weergegeven als een speciaal pad.

!!! warning "Publiceer alleen de applicatiemap"

    De release bevat databasescripts en projectbestanden buiten `web/`. Ze hoeven niet openbaar toegankelijk te zijn.

## 2. Maak de database

=== "MySQL of MariaDB"

    Maak de database en laad vervolgens het schema dat bij de release is geleverd:

    ```console
    mysqladmin create mrbs
    mysql mrbs < tables.my.sql
    ```

=== "PostgreSQL"

    Maak een UTF-8-database en laad het schema PostgreSQL:

    ```console
    createdb -E UTF8 -T template0 mrbs
    psql -a -f tables.pg.sql mrbs
    ```

    Controleer `grant.pg.sql` als het databaseaccount van de toepassing expliciete machtigingen nodig heeft.

De schemascripts gebruiken het tabelvoorvoegsel `mrbs_`. Als u `$db_tbl_prefix` wijzigt, moet u hetzelfde voorvoegsel consequent op het schema toepassen.

## 3. Maak de configuratie

Kopieer het voorbeeldbestand:

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Bewerk `config.inc.php` en stel minimaal de tijdzone en databaseverbinding in:

```php
$timezone = "Europe/Berlin";

$url_base = "https://rooms.example.org";
$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = "mrbs_";
```

Bewaar `$db_login` en `$db_password` in een bestand buiten de webroot. Laad het in `config.inc.php` via een absoluut pad.

`/etc/mrbs/database-secrets.php`

```php
<?php
$db_login = "mrbs";
$db_password = "replace-this-password";
```

Gebruik voor PostgreSQL:

```php
$dbsys = "pgsql";
```

Geef alleen het webserveraccount en vertrouwde beheerders leesrechten voor beide bestanden.

Bij `db` vereist wachtwoordherstel de volledige openbare URL in `$url_base`, inclusief protocol, host en pad. Anders verdwijnt de link en gaan aanvragen terug naar de aanmeldpagina.

## 4. Open MRBS

Bezoek de geconfigureerde URL, bijvoorbeeld:

```text
https://rooms.example.org/
```

Met de standaardverificatiemethode `db` wordt u door MRBS gevraagd de eerste beheerder aan te maken. Ga verder met [Eerste opstelling](first-setup.md).

## Eigendom van de configuratie

Bewerk `systemdefaults.inc.php` of `areadefaults.inc.php` niet. Kopieer alleen de instellingen die u moet overschrijven naar `config.inc.php`.

Deze scheiding is van belang tijdens upgrades:

- `systemdefaults.inc.php` bevat standaardinstellingen voor applicaties;
- `areadefaults.inc.php` bevat standaardwaarden voor nieuw gemaakte gebouwen;
- `config.inc.php` bevat uw installatiespecifieke overschrijvingen.
