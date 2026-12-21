# Konfigurasjon

MRBS laster først inn programmets standardverdier og bruker deretter overstyringer som gjelder for den enkelte installasjonen.

## Konfigurasjonsfiler

| Fil | Formål | Redigere direkte? |
| --- | --- | --- |
| `config.inc.php` | Nettstedsspesifikke innstillinger og hemmeligheter | Ja |
| `config.inc.php-sample` | Utgangspunkt for en ny konfigurasjon | Kopier det |
| `systemdefaults.inc.php` | Dokumenterte programstandarder | Ingen |
| `areadefaults.inc.php` | Standarder for nyopprettede områder | Ingen |

For å endre en innstilling, kopier den relevante oppgaven fra en standardfil til `config.inc.php`, og endre deretter den kopierte verdien.

```php
// Copied from systemdefaults.inc.php and overridden for this site.
$default_view = "week";
```

!!! danger "Ikke utsett konfigurasjon"

    `config.inc.php` inneholder database og muligens e-post- eller identitetsleverandørlegitimasjon. Begrens filtilgang og forplikt aldri en produksjonskonfigurasjon.

## Minimal konfigurasjon

En ny installasjon krever normalt:

```php
$timezone = "Europe/Berlin";

$url_base = "https://example.org/mrbs";
$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = "mrbs_";
```

Lagre `$db_login` og `$db_password` i en fil utenfor nettroten. Last den inn i [`config.inc.php`](../getting-started/installation.md) med en absolutt sti.

[Tilbakestill passord](../authentication/database.md) · `db` / `$url_base`

## System- og områdestandarder

Systemstandarder gjelder globalt med mindre de overstyres. Områdestandarder initialiserer nye områdeposter.

For eksisterende områder, bruk administrasjonsgrensesnittet. Dette er en vanlig kilde til forvirring: å endre en områdestandard omskriver ikke eksisterende databaseposter.

## Organiser lokale overstyringer

Hold relaterte overstyringer sammen:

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

Legg til en kort grunn for ikke-åpenbare innstillinger. Unngå å kopiere hele standardfilen fordi det gjør fremtidige oppgraderinger vanskeligere å se.

## Bruk endringer trygt

1. Sikkerhetskopier `config.inc.php`.
2. Endre en relatert gruppe med innstillinger.
3. Sjekk PHP syntaks:

   ```console
   php -l config.inc.php
   ```

4. Test som administrator, vanlig bruker og avlogget besøkende.
5. Hold legitimasjon borte fra logger, skjermbilder og problemrapporter.

Bruk [konfigurasjonsreferanse](../reference/configuration.md) for å finne den riktige gruppen med innstillinger. For en fullstendig arbeidsflyt for oppsett og vedlikehold, se [`config.inc.php` i dybden](config-file.md).
