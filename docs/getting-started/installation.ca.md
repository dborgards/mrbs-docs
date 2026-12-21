# Instal·lació

Una instal·lació d'MRBS consta de tres parts: els fitxers de l'aplicació, les taules de la base de dades i la configuració del lloc.

## 1. Instal·leu els fitxers de l'aplicació

Baixeu MRBS 1.14.0 i descomprimiu-lo fora de l'arrel web. Publiqueu el contingut del directori `web/` a l'URL on vulgueu oferir MRBS.

Per exemple:

```console
curl -fL https://github.com/meeting-room-booking-system/mrbs-code/archive/refs/tags/v1.14.0.tar.gz -o mrbs-1.14.0.tar.gz
tar -xzf mrbs-1.14.0.tar.gz
cd mrbs-code-1.14.0
cp -R web /var/www/mrbs
```

Configureu el servidor web perquè `/var/www/mrbs` sigui l'arrel de documents de l'aplicació o quedi exposat mitjançant una ruta específica.

!!! warning "Publica només el directori de l'aplicació"

    La versió conté scripts de base de dades i fitxers del projecte fora de `web/`. Aquests fitxers no han de ser accessibles públicament.

## 2. Creeu la base de dades

=== "MySQL o MariaDB"

    Creeu la base de dades i, a continuació, carregueu l'esquema subministrat amb la versió:

    ```console
    mysqladmin create mrbs
    mysql mrbs < tables.my.sql
    ```

=== "PostgreSQL"

    Creeu una base de dades UTF-8 i carregueu l'esquema PostgreSQL:

    ```console
    createdb -E UTF8 -T template0 mrbs
    psql -a -f tables.pg.sql mrbs
    ```

    Reviseu `grant.pg.sql` si el compte que utilitza l'aplicació necessita permisos explícits.

Els scripts de l'esquema utilitzen el prefix de taula `mrbs_`. Si canvieu `$db_tbl_prefix`, apliqueu el mateix prefix de manera coherent a tot l'esquema.

## 3. Creeu la configuració

Copieu el fitxer de mostra:

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Editeu `config.inc.php` i definiu com a mínim la zona horària i la connexió amb la base de dades:

```php
$timezone = "Europe/Berlin";

$url_base = "https://rooms.example.org";
$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = "mrbs_";
```

Deseu `$db_login` i `$db_password` en un fitxer fora de l’arrel web. Incloeu-lo a `config.inc.php` amb un camí absolut.

`/etc/mrbs/database-secrets.php`

```php
<?php
$db_login = "mrbs";
$db_password = "replace-this-password";
```

Per a PostgreSQL, utilitzeu:

```php
$dbsys = "pgsql";
```

Limiteu la lectura de tots dos fitxers al compte del servidor web i als administradors de confiança.

Amb `db`, restablir la contrasenya requereix l’URL públic complet a `$url_base`, amb protocol, servidor i camí. Si falta, s’amaga l’enllaç i les sol·licituds tornen a l’inici de sessió.

## 4. Obriu MRBS

Visiteu l'URL configurat, per exemple:

```text
https://rooms.example.org/
```

Amb el mètode d'autenticació predeterminat `db`, MRBS us demanarà que creeu el primer administrador. A continuació, seguiu la [configuració inicial](first-setup.md).

## Propietat de la configuració

No editeu `systemdefaults.inc.php` ni `areadefaults.inc.php`. Copieu a `config.inc.php` únicament els paràmetres que necessiteu sobreescriure.

Aquesta separació és important durant les actualitzacions:

- `systemdefaults.inc.php` conté els valors predeterminats de l'aplicació;
- `areadefaults.inc.php` conté els valors predeterminats per a les àrees de nova creació;
- `config.inc.php` conté les substitucions específiques de la instal·lació.
