# Konfiguration

MRBS indlæser standardindstillinger fra applikationen og anvender derefter installationsspecifikke tilsidesættelser.

## Konfigurationsfiler

| Fil | Formål | Redigere direkte? |
| --- | --- | --- |
| `config.inc.php` | Stedspecifikke indstillinger og hemmeligheder | Ja |
| `config.inc.php-sample` | Udgangspunkt for en ny konfiguration | Kopier det |
| `systemdefaults.inc.php` | Dokumenterede applikationsstandarder | Ingen |
| `areadefaults.inc.php` | Standarder for nyoprettede områder | Ingen |

For at ændre en indstilling skal du kopiere den relevante opgave fra en standardfil til `config.inc.php` og derefter ændre den kopierede værdi.

```php
// Copied from systemdefaults.inc.php and overridden for this site.
$default_view = "week";
```

!!! danger "Udsæt ikke konfiguration"

    `config.inc.php` indeholder database og muligvis e-mail- eller identitetsudbyderoplysninger. Begræns filadgang og forpligt aldrig en produktionskonfiguration.

## Minimal konfiguration

En ny installation kræver normalt:

```php
$timezone = "Europe/Berlin";

$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
$db_login = "mrbs";
$db_password = "replace-this-password";
$db_tbl_prefix = "mrbs_";
```

## System- og områdestandarder

Systemstandarder gælder globalt, medmindre de tilsidesættes. Områdestandarder initialiserer nye områderegistreringer.

For eksisterende områder, brug administrationsgrænsefladen. Dette er en almindelig kilde til forvirring: Ændring af en områdestandard omskriver ikke eksisterende databaseposter.

## Organiser lokale tilsidesættelser

Hold relaterede tilsidesættelser sammen:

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

Tilføj en kort grund til ikke-indlysende indstillinger. Undgå at kopiere hele standardfilen, da det gør fremtidige opgraderinger sværere at gennemgå.

## Anvend ændringer sikkert

1. Sikkerhedskopier `config.inc.php`.
2. Skift en relateret gruppe af indstillinger.
3. Tjek PHP syntaks:

   ```console
   php -l config.inc.php
   ```

4. Test som administrator, normal bruger og logget ud.
5. Hold legitimationsoplysninger ude af logfiler, skærmbilleder og problemrapporter.

Brug [konfigurationsreference](../reference/configuration.md) til at finde den rigtige gruppe af indstillinger. Se [`config.inc.php` i dybden](config-file.md) for en komplet opsætnings- og vedligeholdelsesarbejdsgang.