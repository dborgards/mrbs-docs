# Asennus

MRBS-asennuksessa on kolme osaa: sovellustiedostot, tietokantataulukot ja sivuston määritykset.

## 1. Asenna sovellustiedostot

Lataa versio MRBS 1.12.2 ja pura se verkkojuuren ulkopuolella. Julkaise sen hakemiston `web/` sisältö URL-osoitteessa, jossa MRBS pitäisi olla saatavilla.

Esimerkiksi:

```console
tar -xzf mrbs-1.12.2.tar.gz
cp -R mrbs-1.12.2/web /var/www/mrbs
```

Määritä verkkopalvelin siten, että `/var/www/mrbs` on sovelluksen asiakirjan juuri tai se näkyy erillisenä poluna.

!!! warning "Julkaise vain sovellushakemisto"

    Julkaisu sisältää tietokantakomentotiedostoja ja projektitiedostoja numeron `web/` ulkopuolella. Niiden ei tarvitse olla julkisesti saatavilla.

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

Kaavakomentosarjat käyttävät taulukon etuliitettä `mrbs_`. Jos muutat `$db_tbl_prefix`, käytä samaa etuliitettä johdonmukaisesti skeemassa.

## 3. Luo kokoonpano

Kopioi mallitiedosto:

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Muokkaa `config.inc.php` ja aseta ainakin aikavyöhyke ja tietokantayhteys:

```php
$timezone = "Europe/Berlin";

$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
$db_login = "mrbs";
$db_password = "replace-this-password";
$db_tbl_prefix = "mrbs_";
```

Käytä numeroa PostgreSQL varten:

```php
$dbsys = "pgsql";
```

Pidä `config.inc.php` vain verkkopalvelintilin ja luotettujen järjestelmänvalvojien luettavissa, koska se sisältää tunnistetiedot.

## 4. Avaa MRBS

Käy määritetyssä URL-osoitteessa, esimerkiksi:

```text
https://rooms.example.org/
```

Oletustodennusmenetelmällä `db` MRBS kehottaa sinua luomaan ensimmäisen järjestelmänvalvojan. Jatka numerolla [Ensimmäinen asennus](first-setup.md).

## Määrityksen omistajuus

Älä muokkaa numeroita `systemdefaults.inc.php` tai `areadefaults.inc.php`. Kopioi vain ohitettavat asetukset kohtaan `config.inc.php`.

Tällä erottelulla on merkitystä päivitysten aikana:

- `systemdefaults.inc.php` sisältää sovelluksen oletusasetukset;
- `areadefaults.inc.php` sisältää oletusasetukset äskettäin luoduille alueille;
- `config.inc.php` sisältää asennuskohtaiset ohitukset.