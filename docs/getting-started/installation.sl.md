# Namestitev

Namestitev MRBS sestavljajo trije deli: datoteke aplikacije, tabele podatkovne zbirke in konfiguracija spletnega mesta.

## 1. Namestite datoteke aplikacije

Prenesite izdajo MRBS 1.14.2 in jo razpakirajte zunaj spletnega korena. Objavite vsebino njegovega imenika `web/` na naslovu URL, kjer bi moral biti na voljo MRBS.

Na primer:

```console
curl -fL https://github.com/meeting-room-booking-system/mrbs-code/archive/refs/tags/v1.14.2.tar.gz -o mrbs-1.14.2.tar.gz
tar -xzf mrbs-1.14.2.tar.gz
cd mrbs-code-1.14.2
cp -R web /var/www/mrbs
```

Konfigurirajte spletni strežnik tako, da je `/var/www/mrbs` koren dokumenta aplikacije ali pa je izpostavljen kot namenska pot.

!!! warning "Objavi samo imenik aplikacij"

    Izdaja vsebuje skripte baze podatkov in projektne datoteke zunaj `web/`. Ni nujno, da so javno dostopni.

## 2. Ustvarite bazo podatkov

=== "MySQL ali MariaDB"

    Ustvarite bazo podatkov in nato naložite shemo, ki je priložena izdaji:

    ```console
    mysqladmin create mrbs
    mysql mrbs < tables.my.sql
    ```

=== "PostgreSQL"

    Ustvarite bazo podatkov UTF-8 in naložite shemo PostgreSQL:

    ```console
    createdb -E UTF8 -T template0 mrbs
    psql -a -f tables.pg.sql mrbs
    ```

    Preglejte `grant.pg.sql`, če račun baze podatkov izvajalnega časa potrebuje izrecna dovoljenja.

Skripti sheme uporabljajo predpono tabele `mrbs_`. Če spremenite `$db_tbl_prefix`, dosledno uporabite isto predpono za shemo.

## 3. Ustvarite konfiguracijo

Kopirajte vzorčno datoteko:

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Uredite `config.inc.php` in nastavite vsaj časovni pas in povezavo z bazo podatkov:

```php
$timezone = "Europe/Berlin";

$url_base = "https://rooms.example.org";
$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = "mrbs_";
```

Shranite `$db_login` in `$db_password` v datoteko zunaj korenskega imenika spletnega mesta. Vključite jo v `config.inc.php` z absolutno potjo.

`/etc/mrbs/database-secrets.php`

```php
<?php
$db_login = "mrbs";
$db_password = "replace-this-password";
```

Za PostgreSQL uporabite:

```php
$dbsys = "pgsql";
```

Branje obeh datotek dovolite samo računu spletnega strežnika in zaupanja vrednim skrbnikom.

Za ponastavitev gesla pri `db` v `$url_base` vnesite celoten javni URL s protokolom, gostiteljem in potjo. Sicer se povezava skrije, zahteve pa se preusmerijo na prijavo.

## 4. Odprite MRBS

Obiščite konfigurirani URL, na primer:

```text
https://rooms.example.org/
```

S privzeto metodo preverjanja pristnosti `db` vas MRBS pozove, da ustvarite prvega skrbnika. Nadaljujte z [Prva postavitev](first-setup.md).

## Lastništvo konfiguracije

Ne urejajte `systemdefaults.inc.php` ali `areadefaults.inc.php`. Kopirajte samo nastavitve, ki jih morate preglasiti v `config.inc.php`.

Ta ločitev je pomembna med nadgradnjami:

- `systemdefaults.inc.php` vsebuje privzete nastavitve aplikacije;
- `areadefaults.inc.php` vsebuje privzete vrednosti za novo ustvarjena področja;
- `config.inc.php` vsebuje vaše preglasitve, specifične za namestitev.
