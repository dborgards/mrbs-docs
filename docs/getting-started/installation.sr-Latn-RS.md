# Instalacija

MRBS instalacija ima tri dela: datoteke aplikacije, tabele baze podataka i konfiguraciju sajta.

## 1. Instalirajte datoteke aplikacije

Preuzmite izdanje MRBS 1.14.0 i raspakujte ga van korena veba. Objavite sadržaj njegovog direktorijuma `web/` na URL adresi gde bi MRBS trebalo da bude dostupno.

na primer:

```console
curl -fL https://github.com/meeting-room-booking-system/mrbs-code/archive/refs/tags/v1.14.0.tar.gz -o mrbs-1.14.0.tar.gz
tar -xzf mrbs-1.14.0.tar.gz
cd mrbs-code-1.14.0
cp -R web /var/www/mrbs
```

Konfigurišite veb server tako da `/var/www/mrbs` bude koren dokumenta aplikacije ili da bude izložen kao namenska putanja.

!!! warning „Objavi samo direktorijum aplikacije“

    Izdanje sadrži skripte baze podataka i projektne datoteke izvan `web/`. Oni ne moraju biti javno dostupni.

## 2. Kreirajte bazu podataka

=== „MySQL ili MariaDB“

    Kreirajte bazu podataka, a zatim učitajte šemu isporučenu sa izdanjem:

    ```console
    mysqladmin create mrbs
    mysql mrbs < tables.my.sql
    ```

=== "PostgreSQL"

    Napravite UTF-8 bazu podataka i učitajte šemu PostgreSQL:

    ```console
    createdb -E UTF8 -T template0 mrbs
    psql -a -f tables.pg.sql mrbs
    ```

    Pregledajte `grant.pg.sql` da li nalogu baze podataka vremena izvršavanja treba izričite dozvole.

Skripte šeme koriste prefiks tabele `mrbs_`. Ako promenite `$db_tbl_prefix`, primenite isti prefiks dosledno na šemu.

## 3. Kreirajte konfiguraciju

Kopirajte datoteku uzorka:

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Uredite `config.inc.php` i postavite barem vremensku zonu i vezu sa bazom podataka:

```php
$timezone = "Europe/Berlin";

$url_base = "https://rooms.example.org";
$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = "mrbs_";
```

Sačuvajte `$db_login` i `$db_password` u datoteci izvan osnovnog direktorijuma veb lokacije. Uključite je u `config.inc.php` pomoću apsolutne putanje.

`/etc/mrbs/database-secrets.php`

```php
<?php
$db_login = "mrbs";
$db_password = "replace-this-password";
```

Za PostgreSQL koristite:

```php
$dbsys = "pgsql";
```

Dozvolite čitanje obe datoteke samo nalogu veb servera i administratorima od poverenja.

Za resetovanje lozinke uz `db` unesite u `$url_base` punu javnu URL adresu sa protokolom, imenom servera i putanjom. U suprotnom se veza skriva, a zahtevi vraćaju na prijavu.

## 4. Otvori MRBS

Posetite konfigurisani URL, na primer:

```text
https://rooms.example.org/
```

Sa podrazumevanim `db` metodom autentifikacije, MRBS od vas traži da kreirate prvog administratora. Nastavite sa [Prvo podešavanje](first-setup.md).

## Vlasništvo nad konfiguracijom

Nemojte uređivati `systemdefaults.inc.php` ili `areadefaults.inc.php`. Kopirajte samo podešavanja koja treba da zamenite u `config.inc.php`.

Ovo razdvajanje je važno tokom nadogradnje:

- `systemdefaults.inc.php` sadrži podrazumevane vrednosti aplikacije;
- `areadefaults.inc.php` sadrži podrazumevane vrednosti za novokreirane oblasti;
- `config.inc.php` sadrži vaše zamene specifične za instalaciju.
