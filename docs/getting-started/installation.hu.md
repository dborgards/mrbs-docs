# Telepítés

Az MRBS telepítés három részből áll: alkalmazásfájlokból, adatbázistáblákból és helykonfigurációból.

## 1. Telepítse az alkalmazásfájlokat

Töltse le az MRBS 1.14.0-s kiadást, és csomagolja ki a webgyökéren kívül. Tegye közzé a `web/` könyvtár tartalmát azon az URL-címen, ahol az MRBS elérhetőnek kell lennie.

Például:

```console
curl -fL https://github.com/meeting-room-booking-system/mrbs-code/archive/refs/tags/v1.14.0.tar.gz -o mrbs-1.14.0.tar.gz
tar -xzf mrbs-1.14.0.tar.gz
cd mrbs-code-1.14.0
cp -R web /var/www/mrbs
```

Állítsa be a webszervert úgy, hogy a `/var/www/mrbs` legyen az alkalmazás dokumentumának gyökere, vagy dedikált elérési útként legyen látható.

!!! warning "Csak az alkalmazáskönyvtár közzététele"

    A kiadás adatbázis-szkripteket és projektfájlokat tartalmaz a `web/` számon kívül. Nem szükséges, hogy nyilvánosan hozzáférhetőek legyenek.

## 2. Hozza létre az adatbázist

=== "MySQL vagy MariaDB"

    Hozza létre az adatbázist, majd töltse be a kiadáshoz mellékelt sémát:

    ```console
    mysqladmin create mrbs
    mysql mrbs < tables.my.sql
    ```

=== "PostgreSQL"

    Hozzon létre egy UTF-8 adatbázist, és töltse be a PostgreSQL sémát:

    ```console
    createdb -E UTF8 -T template0 mrbs
    psql -a -f tables.pg.sql mrbs
    ```

    Tekintse át az `grant.pg.sql`-t, ha a futásidejű adatbázisfióknak kifejezett engedélyekre van szüksége.

A séma szkriptek a `mrbs_` táblázat előtagot használják. Ha módosítja a `$db_tbl_prefix` értéket, alkalmazza következetesen ugyanazt az előtagot a sémára.

## 3. Hozza létre a konfigurációt

Másolja a mintafájlt:

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Szerkessze a `config.inc.php`-t, és állítsa be legalább az időzónát és az adatbázis-kapcsolatot:

```php
$timezone = "Europe/Berlin";

$url_base = "https://rooms.example.org";
$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = "mrbs_";
```

Mentse a `$db_login` és `$db_password` értékét a webes gyökérkönyvtáron kívüli fájlba. A `config.inc.php` fájlban abszolút elérési úttal töltse be.

`/etc/mrbs/database-secrets.php`

```php
<?php
$db_login = "mrbs";
$db_password = "replace-this-password";
```

A PostgreSQL esetén használja:

```php
$dbsys = "pgsql";
```

Mindkét fájlhoz csak a webszerver fiókjának és a megbízható rendszergazdáknak adjon olvasási jogot.

A `db` használatakor a jelszó visszaállításához az `$url_base` értéke a teljes nyilvános URL legyen protokollal, gépnévvel és útvonallal. Máskülönben a hivatkozás eltűnik, és a kérés a bejelentkezéshez irányít.

## 4. Nyissa meg az MRBS-t

Látogassa meg a beállított URL-t, például:

```text
https://rooms.example.org/
```

Az alapértelmezett `db` hitelesítési módszerrel az MRBS kéri az első rendszergazda létrehozását. Folytassa a következővel: [Első beállítás](first-setup.md).

## Konfiguráció tulajdonjoga

Ne szerkessze a `systemdefaults.inc.php` vagy a `areadefaults.inc.php` címet. Csak a felülírandó beállításokat másolja a `config.inc.php`-be.

Ez a szétválasztás számít a frissítések során:

- `systemdefaults.inc.php` tartalmazza az alkalmazás alapértelmezett beállításait;
- A `areadefaults.inc.php` alapértelmezett értékeket tartalmaz az újonnan létrehozott területekhez;
- A `config.inc.php` tartalmazza a telepítésspecifikus felülírásait.
