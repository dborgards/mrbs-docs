# Konfiguracija

MRBS naloži privzete nastavitve iz aplikacije, nato pa uporabi preglasitve, specifične za namestitev.

## Configuration files

| Datoteka | Namen | Urediti neposredno? |
| --- | --- | --- |
| `config.inc.php` | Site-specific settings and secrets | ja |
| `config.inc.php-sample` | Starting point for a new configuration | Kopiraj |
| `systemdefaults.inc.php` | Documented application defaults | št |
| `areadefaults.inc.php` | Defaults for newly created areas | št |

To change a setting, copy the relevant assignment from a defaults file into `config.inc.php`, then change the copied value.

```php
// Copied from systemdefaults.inc.php and overridden for this site.
$default_view = "week";
```

!!! danger "Do not expose configuration"

    `config.inc.php` contains database and possibly mail or identity-provider credentials. Restrict file access and never commit a production configuration.

## Minimalna konfiguracija

A new installation normally requires:

```php
$timezone = "Europe/Berlin";

$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
$db_login = "mrbs";
$db_password = "replace-this-password";
$db_tbl_prefix = "mrbs_";
```

## Privzete nastavitve sistema in območja

System defaults apply globally unless overridden. Area defaults initialize new area records.

For existing areas, use the administration interface. This is a common source of confusion: changing an area default does not rewrite existing database records.

## Organizirajte lokalne preglasitve

Keep related overrides together:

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

Dodajte kratek razlog za neočitne nastavitve. Avoid copying the whole defaults file because that makes future upgrades harder to review.

## Apply changes safely

1. Varnostno kopiraj `config.inc.php`.
2. Change one related group of settings.
3. Check PHP syntax:

   ```console
   php -l config.inc.php
   ```

4. Test as an administrator, normal user, and signed-out visitor.
5. Keep credentials out of logs, screenshots, and issue reports.

Use the [sklic na konfiguracijo](../reference/configuration.md) to find the right group of settings. For a complete setup and maintenance workflow, see [`config.inc.php` v globino](config-file.md).