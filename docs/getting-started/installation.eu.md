# Instalazioa

MRBS instalazio batek hiru zati ditu: aplikazio-fitxategiak, datu-baseen taulak eta gunearen konfigurazioa.

## 1. Instalatu aplikazioaren fitxategiak

Deskargatu MRBS 1.12.2 bertsioa eta deskonpaktatu web errotik kanpo. Argitaratu bere `web/` direktorioaren edukia MRBS eskuragarri egon behar den URLan.

Adibidez:

```console
tar -xzf mrbs-1.12.2.tar.gz
cp -R mrbs-1.12.2/web /var/www/mrbs
```

Konfiguratu web zerbitzaria `/var/www/mrbs` aplikazioaren dokumentuaren erroa izan dadin edo bide dedikatu gisa agertu dadin.

!!! warning "Argitaratu aplikazioen direktorioa bakarrik"

    Oharra `web/` kanpoko datu-baseko script-ak eta proiektu-fitxategiak ditu. Ez dira publikoki irisgarriak izan behar.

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

    Berrikusi `grant.pg.sql` exekuzio-denborako datu-basearen kontuak baimen esplizituak behar baditu.

Eskema-scriptek `mrbs_` taula-aurrizkia erabiltzen dute. `$db_tbl_prefix` aldatzen baduzu, aplikatu aurrizki bera eskemari koherentziaz.

## 3. Sortu konfigurazioa

Kopiatu lagin fitxategia:

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Editatu `config.inc.php` eta ezarri gutxienez ordu-eremua eta datu-basearen konexioa:

```php
$timezone = "Europe/Berlin";

$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
$db_login = "mrbs";
$db_password = "replace-this-password";
$db_tbl_prefix = "mrbs_";
```

PostgreSQLrako, erabili:

```php
$dbsys = "pgsql";
```

Mantendu `config.inc.php` web-zerbitzariko kontuek eta administratzaile fidagarriek soilik irakur dezaketen kredentzialak dituelako.

## 4. Ireki MRBS

Bisitatu konfiguratutako URLa, adibidez:

```text
https://rooms.example.org/
```

`db` autentifikazio-metodo lehenetsiarekin, MRBS lehen administratzailea sortzeko eskatzen dizu. Jarraitu [Lehenengo konfigurazioa](first-setup.md)-rekin.

## Konfigurazioaren jabetza

Ez editatu `systemdefaults.inc.php` edo `areadefaults.inc.php`. Kopiatu gainidatzi behar dituzun ezarpenak soilik `config.inc.php` atalean.

Bereizketa honek garrantzi handia du bertsio berritzeko garaian:

- `systemdefaults.inc.php` aplikazioaren lehenetsiak ditu;
- `areadefaults.inc.php`-k sortu berri diren eremuen lehenetsiak ditu;
- `config.inc.php`-ek zure instalazioaren gainidatziak ditu.