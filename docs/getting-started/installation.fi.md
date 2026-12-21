# Asennus

MRBS-asennuksessa on kolme osaa: sovellustiedostot, tietokantataulukot ja sivuston määritykset.

## 1. Asenna sovellustiedostot

Lataa MRBS 1.14.0 ja pura se verkkopalvelimen julkisen hakemiston ulkopuolelle. Julkaise `web/`-hakemiston sisältö URL-osoitteessa, jossa MRBS:n on tarkoitus olla käytettävissä.

Esimerkiksi:

```console
curl -fL https://github.com/meeting-room-booking-system/mrbs-code/archive/refs/tags/v1.14.0.tar.gz -o mrbs-1.14.0.tar.gz
tar -xzf mrbs-1.14.0.tar.gz
cd mrbs-code-1.14.0
cp -R web /var/www/mrbs
```

Määritä verkkopalvelin siten, että `/var/www/mrbs` on sovelluksen dokumenttijuuri tai julkaistaan erillisenä polkuna.

!!! warning "Julkaise vain sovellushakemisto"

    Jakelu sisältää tietokantaskriptejä ja projektitiedostoja `web/`-hakemiston ulkopuolella. Ne eivät saa olla julkisesti saatavilla.

## 2. Luo tietokanta

=== "MySQL tai MariaDB"

    Luo tietokanta ja lataa sitten julkaisun mukana toimitettu skeema:

    ```console
    mysqladmin create mrbs
    mysql mrbs < tables.my.sql
    ```

=== "PostgreSQL"

    Luo UTF-8-tietokanta ja lataa PostgreSQL-skeema:

    ```console
    createdb -E UTF8 -T template0 mrbs
    psql -a -f tables.pg.sql mrbs
    ```

    Tarkista `grant.pg.sql`, jos ajonaikaisen tietokannan tili tarvitsee nimenomaisia käyttöoikeuksia.

Skeemaskriptit käyttävät taulujen etuliitettä `mrbs_`. Jos muutat `$db_tbl_prefix`-asetusta, käytä samaa etuliitettä johdonmukaisesti skeemassa.

## 3. Luo kokoonpano

Kopioi mallitiedosto:

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Muokkaa `config.inc.php` ja aseta ainakin aikavyöhyke ja tietokantayhteys:

```php
$timezone = "Europe/Berlin";

$url_base = "https://rooms.example.org";
$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = "mrbs_";
```

Tallenna `$db_login` ja `$db_password` tiedostoon verkkojuuren ulkopuolelle. Lataa tiedosto kohdassa `config.inc.php` käyttäen absoluuttista polkua.

`/etc/mrbs/database-secrets.php`

```php
<?php
$db_login = "mrbs";
$db_password = "replace-this-password";
```

Käytä PostgreSQL:n kanssa:

```php
$dbsys = "pgsql";
```

Anna molempien tiedostojen lukuoikeus vain verkkopalvelimen käyttäjätilille ja luotetuille ylläpitäjille.

Kun käytössä on `db`, salasanan palautus edellyttää, että `$url_base` sisältää koko julkisen URL-osoitteen protokollasta palvelinnimeen ja polkuun. Muuten linkki piilotetaan ja pyynnöt ohjataan kirjautumissivulle.

## 4. Avaa MRBS

Käy määritetyssä URL-osoitteessa, esimerkiksi:

```text
https://rooms.example.org/
```

Oletustodennusmenetelmällä `db` MRBS pyytää luomaan ensimmäisen järjestelmänvalvojan. Jatka kohtaan [Alkumääritykset](first-setup.md).

## Määrityksen omistajuus

Älä muokkaa tiedostoja `systemdefaults.inc.php` tai `areadefaults.inc.php`. Kopioi vain ohitettavat asetukset tiedostoon `config.inc.php`.

Tällä erottelulla on merkitystä päivitysten aikana:

- `systemdefaults.inc.php` sisältää sovelluksen oletusasetukset;
- `areadefaults.inc.php` sisältää oletusasetukset äskettäin luoduille alueille;
- `config.inc.php` sisältää asennuskohtaiset ohitukset.
