# Instalace

Instalace MRBS má tři části: aplikační soubory, databázové tabulky a konfiguraci webu.

## 1. Nainstalujte soubory aplikace

Stáhněte si vydání MRBS 1.12.2 a rozbalte jej mimo webový kořenový adresář. Zveřejněte obsah jeho adresáře `web/` na URL, kde by mělo být MRBS dostupné.

Například:

```console
tar -xzf mrbs-1.12.2.tar.gz
cp -R mrbs-1.12.2/web /var/www/mrbs
```

Nakonfigurujte webový server tak, aby `/var/www/mrbs` byl kořen dokumentu aplikace nebo byl vystaven jako vyhrazená cesta.

!!! warning "Publikovat pouze adresář aplikace"

    Vydání obsahuje databázové skripty a soubory projektu mimo `web/`. Nemusí být veřejně přístupné.

## 2. Vytvořte databázi

=== "MySQL nebo MariaDB"

    Vytvořte databázi a poté načtěte schéma dodávané s vydáním:

    ```console
    mysqladmin create mrbs
    mysql mrbs < tables.my.sql
    ```

=== "PostgreSQL"

    Vytvořte databázi UTF-8 a načtěte schéma PostgreSQL:

    ```console
    createdb -E UTF8 -T template0 mrbs
    psql -a -f tables.pg.sql mrbs
    ```

    Zkontrolujte `grant.pg.sql`, zda účet runtime databáze potřebuje explicitní oprávnění.

Skripty schématu používají předponu tabulky `mrbs_`. Pokud změníte `$db_tbl_prefix`, použijte stejnou předponu konzistentně na schéma.

## 3. Vytvořte konfiguraci

Zkopírujte ukázkový soubor:

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Upravte `config.inc.php` a nastavte alespoň časové pásmo a připojení k databázi:

```php
$timezone = "Europe/Berlin";

$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
$db_login = "mrbs";
$db_password = "replace-this-password";
$db_tbl_prefix = "mrbs_";
```

Pro PostgreSQL použijte:

```php
$dbsys = "pgsql";
```

Udržujte `config.inc.php` čitelné pouze pro účet webového serveru a důvěryhodné administrátory, protože obsahuje přihlašovací údaje.

## 4. Otevřete MRBS

Navštivte nakonfigurovanou adresu URL, například:

```text
https://rooms.example.org/
```

S výchozí metodou ověřování `db` vás MRBS vyzve k vytvoření prvního správce. Pokračujte s [První nastavení](first-setup.md).

## Vlastnictví konfigurace

Neupravujte `systemdefaults.inc.php` nebo `areadefaults.inc.php`. Do `config.inc.php` zkopírujte pouze nastavení, která potřebujete přepsat.

Toto oddělení je důležité během upgradů:

- `systemdefaults.inc.php` obsahuje výchozí hodnoty aplikace;
- `areadefaults.inc.php` obsahuje výchozí hodnoty pro nově vytvořené oblasti;
- `config.inc.php` obsahuje přepisy specifické pro vaši instalaci.