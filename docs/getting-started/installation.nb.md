# Installasjon

En MRBS-installasjon har tre deler: applikasjonsfiler, databasetabeller og stedskonfigurasjon.

## 1. Installer programfilene

Last ned MRBS 1.14.0-utgivelsen og pakk den ut utenfor webroten. Publiser innholdet i katalogen `web/` på URL-en der MRBS skal være tilgjengelig.

For eksempel:

```console
curl -fL https://github.com/meeting-room-booking-system/mrbs-code/archive/refs/tags/v1.14.0.tar.gz -o mrbs-1.14.0.tar.gz
tar -xzf mrbs-1.14.0.tar.gz
cd mrbs-code-1.14.0
cp -R web /var/www/mrbs
```

Konfigurer webserveren slik at `/var/www/mrbs` er applikasjonsdokumentroten eller er eksponert som en dedikert bane.

!!! warning "Publiser bare applikasjonskatalogen"

    Utgivelsen inneholder databaseskript og prosjektfiler utenfor `web/`. De trenger ikke være offentlig tilgjengelige.

## 2. Opprett databasen

=== "MySQL eller MariaDB"

    Opprett databasen, og last deretter inn skjemaet som følger med utgivelsen:

    ```console
    mysqladmin create mrbs
    mysql mrbs < tables.my.sql
    ```

=== "PostgreSQL"

    Opprett en UTF-8-database og last inn PostgreSQL-skjemaet:

    ```console
    createdb -E UTF8 -T template0 mrbs
    psql -a -f tables.pg.sql mrbs
    ```

    Se gjennom `grant.pg.sql` hvis applikasjonens databasekonto trenger eksplisitte tillatelser.

Skjemaskriptene bruker `mrbs_` tabellprefikset. Hvis du endrer `$db_tbl_prefix`, bruk det samme prefikset konsekvent på skjemaet.

## 3. Opprett konfigurasjonen

Kopier eksempelfilen:

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Rediger `config.inc.php` og still inn minst tidssonen og databasetilkoblingen:

```php
$timezone = "Europe/Berlin";

$url_base = "https://rooms.example.org";
$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = "mrbs_";
```

Lagre `$db_login` og `$db_password` i en fil utenfor nettroten. Last den inn i `config.inc.php` med en absolutt sti.

`/etc/mrbs/database-secrets.php`

```php
<?php
$db_login = "mrbs";
$db_password = "replace-this-password";
```

For PostgreSQL, bruk:

```php
$dbsys = "pgsql";
```

Gi bare webserverkontoen og betrodde administratorer lesetilgang til begge filene.

Med `db` krever tilbakestilling av passord en fullstendig offentlig URL i `$url_base` med protokoll, vert og sti. Ellers skjules lenken og forespørsler sendes tilbake til innlogging.

## 4. Åpne MRBS

Besøk den konfigurerte URL-en, for eksempel:

```text
https://rooms.example.org/
```

Med standard `db` autentiseringsmetode, ber MRBS deg om å opprette den første administratoren. Fortsett med [Første oppsett](first-setup.md).

## Konfigurasjonseierskap

Ikke rediger `systemdefaults.inc.php` eller `areadefaults.inc.php`. Kopier bare innstillingene du trenger å overstyre til `config.inc.php`.

Denne separasjonen er viktig under oppgraderinger:

- `systemdefaults.inc.php` inneholder programstandarder;
- `areadefaults.inc.php` inneholder standardinnstillinger for nyopprettede områder;
- `config.inc.php` inneholder dine installasjonsspesifikke overstyringer.