# Instalare

O instalare MRBS are trei componente: fișierele aplicației, tabelele bazei de date și configurația site-ului.

## 1. Instalați fișierele aplicației

Descărcați MRBS 1.14.2 și dezarhivați-l în afara rădăcinii documentelor web. Publicați conținutul directorului `web/` la adresa la care doriți să fie disponibil MRBS.

De exemplu:

```console
curl -fL https://github.com/meeting-room-booking-system/mrbs-code/archive/refs/tags/v1.14.2.tar.gz -o mrbs-1.14.2.tar.gz
tar -xzf mrbs-1.14.2.tar.gz
cd mrbs-code-1.14.2
cp -R web /var/www/mrbs
```

Configurați serverul web astfel încât `/var/www/mrbs` să fie rădăcina documentului aplicației sau să fie expus ca o cale dedicată.

!!! warning „Publicați numai directorul aplicației”

    Versiunea conține scripturi de baze de date și fișiere de proiect în afara `web/`. Ele nu trebuie să fie accesibile publicului.

## 2. Creați baza de date

=== „MySQL sau MariaDB”

    Creați baza de date, apoi încărcați schema furnizată cu versiunea:

    ```console
    mysqladmin create mrbs
    mysql mrbs < tables.my.sql
    ```

=== "PostgreSQL"

    Creați o bază de date UTF-8 și încărcați schema PostgreSQL:

    ```console
    createdb -E UTF8 -T template0 mrbs
    psql -a -f tables.pg.sql mrbs
    ```

    Examinați `grant.pg.sql` dacă utilizatorul bazei de date folosit de aplicație are nevoie de permisiuni explicite.

Scripturile de schemă folosesc prefixul de tabel `mrbs_`. Dacă modificați `$db_tbl_prefix`, aplicați același prefix în mod constant schemei.

## 3. Creați configurația

Copiați fișierul exemplu:

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Editați `config.inc.php` și setați cel puțin fusul orar și conexiunea la baza de date:

```php
$timezone = "Europe/Berlin";

$url_base = "https://rooms.example.org";
$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = "mrbs_";
```

Salvați `$db_login` și `$db_password` într-un fișier din afara directorului rădăcină al site-ului. Includeți-l în `config.inc.php` folosind o cale absolută.

`/etc/mrbs/database-secrets.php`

```php
<?php
$db_login = "mrbs";
$db_password = "replace-this-password";
```

Pentru PostgreSQL, utilizați:

```php
$dbsys = "pgsql";
```

Permiteți citirea ambelor fișiere doar contului serverului web și administratorilor de încredere.

Pentru `db`, resetarea parolei necesită în `$url_base` adresa URL publică completă, cu protocol, gazdă și cale. Altfel, linkul este ascuns, iar cererile revin la autentificare.

## 4. Deschideți MRBS

Vizitați adresa URL configurată, de exemplu:

```text
https://rooms.example.org/
```

Cu metoda implicită de autentificare `db`, MRBS vă solicită să creați primul administrator. Continuați cu [Prima configurare](first-setup.md).

## Proprietatea configurației

Nu editați `systemdefaults.inc.php` sau `areadefaults.inc.php`. Copiați numai setările pe care trebuie să le înlocuiți în `config.inc.php`.

Această separare contează în timpul upgrade-urilor:

- `systemdefaults.inc.php` conține valori implicite ale aplicației;
- `areadefaults.inc.php` conține valori implicite pentru zonele nou create;
- `config.inc.php` conține modificările dvs. specifice instalării.
