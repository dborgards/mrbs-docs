# Inštalácia

Inštalácia MRBS pozostáva z troch častí: súborov aplikácie, databázových tabuliek a konfigurácie lokality.

## 1. Nainštalujte súbory aplikácie

Stiahnite si vydanie MRBS 1.14.2 a rozbaľte ho mimo webového koreňa. Zverejnite obsah jeho adresára `web/` na URL, kde by mal byť dostupný MRBS.

Napríklad:

```console
curl -fL https://github.com/meeting-room-booking-system/mrbs-code/archive/refs/tags/v1.14.2.tar.gz -o mrbs-1.14.2.tar.gz
tar -xzf mrbs-1.14.2.tar.gz
cd mrbs-code-1.14.2
cp -R web /var/www/mrbs
```

Nakonfigurujte webový server tak, aby `/var/www/mrbs` bol koreň dokumentu aplikácie alebo aby bol vystavený ako vyhradená cesta.

!!! warning "Publikovať iba adresár aplikácie"

    Vydanie obsahuje databázové skripty a súbory projektu mimo `web/`. Nemusia byť verejne prístupné.

## 2. Vytvorte databázu

=== "MySQL alebo MariaDB"

    Vytvorte databázu a potom načítajte schému dodanú s vydaním:

    ```console
    mysqladmin create mrbs
    mysql mrbs < tables.my.sql
    ```

=== "PostgreSQL"

    Vytvorte databázu UTF-8 a načítajte schému PostgreSQL:

    ```console
    createdb -E UTF8 -T template0 mrbs
    psql -a -f tables.pg.sql mrbs
    ```

    Ak databázový účet aplikácie potrebuje výslovné oprávnenia, skontrolujte `grant.pg.sql`.

Skripty schém používajú predponu tabuľky `mrbs_`. Ak zmeníte `$db_tbl_prefix`, použite rovnakú predponu konzistentne na schému.

## 3. Vytvorte konfiguráciu

Skopírujte vzorový súbor:

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Upravte `config.inc.php` a nastavte aspoň časové pásmo a pripojenie k databáze:

```php
$timezone = "Europe/Berlin";

$url_base = "https://rooms.example.org";
$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = "mrbs_";
```

Uložte `$db_login` a `$db_password` do súboru mimo koreňového adresára webu. Načítajte ho v `config.inc.php` pomocou absolútnej cesty.

`/etc/mrbs/database-secrets.php`

```php
<?php
$db_login = "mrbs";
$db_password = "replace-this-password";
```

Pre PostgreSQL použite:

```php
$dbsys = "pgsql";
```

Čítanie oboch súborov povoľte iba účtu webového servera a dôveryhodným správcom.

Na obnovenie hesla pri `db` nastavte v `$url_base` úplnú verejnú adresu URL s protokolom, hostiteľom a cestou. Inak sa odkaz skryje a požiadavky sa presmerujú na prihlásenie.

## 4. Otvorte MRBS

Navštívte nakonfigurovanú adresu URL, napríklad:

```text
https://rooms.example.org/
```

S predvolenou autentifikačnou metódou `db` vás MRBS vyzve na vytvorenie prvého administrátora. Pokračujte s [Prvé nastavenie](first-setup.md).

## Vlastníctvo konfigurácie

Neupravujte `systemdefaults.inc.php` alebo `areadefaults.inc.php`. Skopírujte iba nastavenia, ktoré potrebujete prepísať, do `config.inc.php`.

Toto oddelenie je dôležité počas aktualizácií:

- `systemdefaults.inc.php` obsahuje predvolené nastavenia aplikácie;
- `areadefaults.inc.php` obsahuje predvolené hodnoty pre novovytvorené oblasti;
- `config.inc.php` obsahuje prepisy špecifické pre vašu inštaláciu.
