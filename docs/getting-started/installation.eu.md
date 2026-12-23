# Instalazioa

MRBS instalazio batek hiru zati ditu: aplikazio-fitxategiak, datu-baseen taulak eta gunearen konfigurazioa.

## 1. Instalatu aplikazioaren fitxategiak

Deskargatu MRBS 1.14.2 bertsioa eta deskonpaktatu web errotik kanpo. Argitaratu bere `web/` direktorioaren edukia MRBS eskuragarri egon behar den URLan.

Adibidez:

```console
curl -fL https://github.com/meeting-room-booking-system/mrbs-code/archive/refs/tags/v1.14.2.tar.gz -o mrbs-1.14.2.tar.gz
tar -xzf mrbs-1.14.2.tar.gz
cd mrbs-code-1.14.2
cp -R web /var/www/mrbs
```

Konfiguratu web-zerbitzaria `/var/www/mrbs` aplikazioaren dokumentu-erroa izan dadin edo bide esklusibo batean argitara dezan.

!!! warning "Argitaratu aplikazioen direktorioa bakarrik"

    Banaketak datu-baseko scriptak eta proiektu-fitxategiak ditu `web/` direktoriotik kanpo. Fitxategi horiek ez dira publikoki eskuragarri egon behar.

## 2. Sortu datu-basea

=== "MySQL edo MariaDB"

    Sortu datu-basea eta, ondoren, kargatu bertsioarekin emandako eskema:

    ```console
    mysqladmin create mrbs
    mysql mrbs < tables.my.sql
    ```

=== "PostgreSQL"

    Sortu UTF-8 datu-base bat eta kargatu PostgreSQL eskema:

    ```console
    createdb -E UTF8 -T template0 mrbs
    psql -a -f tables.pg.sql mrbs
    ```

    Berrikusi `grant.pg.sql`, exekuzioan erabiltzen den datu-baseko kontuak baimen esplizituak behar baditu.

Eskema-scriptek `mrbs_` taula-aurrizkia erabiltzen dute. `$db_tbl_prefix` aldatzen baduzu, aplikatu aurrizki bera eskemari koherentziaz.

## 3. Sortu konfigurazioa

Kopiatu adibide-fitxategia:

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Editatu `config.inc.php` eta ezarri gutxienez ordu-eremua eta datu-basearen konexioa:

```php
$timezone = "Europe/Berlin";

$url_base = "https://rooms.example.org";
$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = "mrbs_";
```

Gorde `$db_login` eta `$db_password` web-erroaren kanpoko fitxategi batean. Kargatu fitxategia `config.inc.php` fitxategitik bide absolutua erabiliz.

`/etc/mrbs/database-secrets.php`

```php
<?php
$db_login = "mrbs";
$db_password = "replace-this-password";
```

PostgreSQLrako, erabili:

```php
$dbsys = "pgsql";
```

Eman bi fitxategiak irakurtzeko baimena web-zerbitzariaren kontuari eta konfiantzazko administratzaileei soilik.

`db` erabiltzean, pasahitza berrezartzeko, ezarri URL publiko osoa `$url_base` aldagaian, protokoloa, ostalaria eta bidea barne. Bestela, esteka ezkutatu eta eskaerak saioa hasteko orrira bideratzen dira.

## 4. Ireki MRBS

Bisitatu konfiguratutako URLa, adibidez:

```text
https://rooms.example.org/
```

`db` autentifikazio-metodo lehenetsiarekin, MRBSk lehen administratzailea sortzeko eskatuko dizu. Jarraitu [Hasierako konfigurazioarekin](first-setup.md).

## Konfigurazioaren jabetza

Ez editatu `systemdefaults.inc.php` edo `areadefaults.inc.php`. Kopiatu gainidatzi behar dituzun ezarpenak bakarrik `config.inc.php` fitxategira.

Bereizketa honek garrantzi handia du bertsio berritzeko garaian:

- `systemdefaults.inc.php` aplikazioaren lehenetsiak ditu;
- `areadefaults.inc.php`-k sortu berri diren eremuen lehenetsiak ditu;
- `config.inc.php`-ek zure instalazioaren gainidatziak ditu.
