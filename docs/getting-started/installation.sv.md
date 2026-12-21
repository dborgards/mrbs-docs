# Installation

En MRBS-installation består av tre delar: programfiler, databastabeller och lokal konfiguration.

## 1. Installera programfilerna

Ladda ner MRBS 1.14.0 och packa upp arkivet utanför webbserverns dokumentrot. Publicera innehållet i katalogen `web/` på den adress där MRBS ska vara tillgängligt.

Till exempel:

```console
curl -fL https://github.com/meeting-room-booking-system/mrbs-code/archive/refs/tags/v1.14.0.tar.gz -o mrbs-1.14.0.tar.gz
tar -xzf mrbs-1.14.0.tar.gz
cd mrbs-code-1.14.0
cp -R web /var/www/mrbs
```

Konfigurera webbservern så att `/var/www/mrbs` är applikationsdokumentets rot eller exponeras som en dedikerad sökväg.

!!! warning "Publicera endast programkatalogen"

    Utgåvan innehåller databasskript och projektfiler utanför `web/`. De behöver inte vara allmänt tillgängliga.

## 2. Skapa databasen

=== "MySQL eller MariaDB"

    Skapa databasen och ladda sedan schemat som medföljer versionen:

    ```console
    mysqladmin create mrbs
    mysql mrbs < tables.my.sql
    ```

=== "PostgreSQL"

    Skapa en UTF-8-databas och ladda PostgreSQL-schemat:

    ```console
    createdb -E UTF8 -T template0 mrbs
    psql -a -f tables.pg.sql mrbs
    ```

    Granska `grant.pg.sql` om programmets databaskonto behöver uttryckliga behörigheter.

Schemaskripten använder tabellprefixet `mrbs_`. Om du ändrar `$db_tbl_prefix`, använd samma prefix konsekvent på schemat.

## 3. Skapa konfigurationen

Kopiera exempelfilen:

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Redigera `config.inc.php` och ställ in åtminstone tidszonen och databasanslutningen:

```php
$timezone = "Europe/Berlin";

$url_base = "https://rooms.example.org";
$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = "mrbs_";
```

Spara `$db_login` och `$db_password` i en fil utanför webbrotkatalogen. Läs in filen i `config.inc.php` med en absolut sökväg.

`/etc/mrbs/database-secrets.php`

```php
<?php
$db_login = "mrbs";
$db_password = "replace-this-password";
```

För PostgreSQL, använd:

```php
$dbsys = "pgsql";
```

Ge endast webbserverns konto och betrodda administratörer läsbehörighet till båda filerna.

Med `db` kräver lösenordsåterställning att `$url_base` innehåller den fullständiga offentliga webbadressen med protokoll, värd och sökväg. Annars döljs länken och förfrågningar går tillbaka till inloggningen.

## 4. Öppna MRBS

Besök den konfigurerade webbadressen, till exempel:

```text
https://rooms.example.org/
```

Med standardautentiseringsmetoden `db` uppmanar MRBS dig att skapa den första administratören. Fortsätt med [Första installationen](first-setup.md).

## Konfigurationsägande

Redigera inte `systemdefaults.inc.php` eller `areadefaults.inc.php`. Kopiera endast de inställningar du behöver åsidosätta till `config.inc.php`.

Denna separation är viktig under uppgraderingar:

- `systemdefaults.inc.php` innehåller applikationsstandardvärden;
- `areadefaults.inc.php` innehåller standardinställningar för nyskapade områden;
- `config.inc.php` innehåller dina installationsspecifika åsidosättningar.
