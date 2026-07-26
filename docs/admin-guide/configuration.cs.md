# Konfigurace

MRBS načte výchozí hodnoty z aplikace a poté použije přepisy specifické pro instalaci.

## Konfigurační soubory

| Soubor | Účel | Upravit přímo? |
| --- | --- | --- |
| `config.inc.php` | Nastavení a tajemství specifická pro daný web | Ano |
| `config.inc.php-sample` | Výchozí bod pro novou konfiguraci | Zkopírujte to |
| `systemdefaults.inc.php` | Dokumentované výchozí hodnoty aplikace | Ne |
| `areadefaults.inc.php` | Výchozí pro nově vytvořené oblasti | Ne |

Chcete-li změnit nastavení, zkopírujte příslušné přiřazení ze souboru výchozích nastavení do `config.inc.php` a poté zkopírovanou hodnotu změňte.

```php
// Copied from systemdefaults.inc.php and overridden for this site.
$default_view = "week";
```

!!! danger "Nevystavovat konfiguraci"

    `config.inc.php` obsahuje databázi a případně přihlašovací údaje poskytovatele pošty nebo identity. Omezit přístup k souborům a nikdy nepotvrdit produkční konfiguraci.

## Minimální konfigurace

Nová instalace obvykle vyžaduje:

```php
$timezone = "Europe/Berlin";

$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
$db_login = "mrbs";
$db_password = "replace-this-password";
$db_tbl_prefix = "mrbs_";
```

## Výchozí nastavení systému a oblasti

Výchozí nastavení systému platí globálně, pokud není přepsáno. Výchozí oblasti inicializují nové záznamy oblastí.

Pro existující oblasti použijte administrační rozhraní. Toto je běžný zdroj nejasností: změna výchozího nastavení oblasti nepřepíše existující záznamy databáze.

## Uspořádejte místní přepisy

Udržujte související přepsání pohromadě:

```php
/******************
 * Authentication
 ******************/
$auth["type"] = "db";
$auth["session"] = "php";

/********
 * Email
 ********/
$mail_settings['admin_backend'] = 'smtp';
$smtp_settings['host'] = 'mail.example.org';
```

Přidejte krátký důvod pro nesrozumitelná nastavení. Vyhněte se kopírování celého výchozího souboru, protože to ztěžuje kontrolu budoucích upgradů.

## Aplikujte změny bezpečně

1. Zálohujte `config.inc.php`.
2. Změňte jednu související skupinu nastavení.
3. Zkontrolujte syntaxi PHP:

   ```console
   php -l config.inc.php
   ```

4. Testujte jako správce, normální uživatel a nepřihlášený návštěvník.
5. Udržujte přihlašovací údaje mimo protokoly, snímky obrazovky a hlášení problémů.

Použijte [odkaz na konfiguraci](../reference/configuration.md) k nalezení správné skupiny nastavení. Kompletní pracovní postup nastavení a údržby viz [`config.inc.php` do hloubky](config-file.md).