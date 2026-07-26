# Instal·lació

Una instal·lació MRBS té tres parts: fitxers d'aplicació, taules de bases de dades i configuració del lloc.

## 1. Instal·leu els fitxers de l'aplicació

Baixeu la versió MRBS 1.12.2 i desempaqueteu-la fora de l'arrel web. Publicar el contingut del seu `web/` directori a l'URL on MRBS hauria d'estar disponible.

Per exemple:

```console
tar -xzf mrbs-1.12.2.tar.gz
cp -R mrbs-1.12.2/web /var/www/mrbs
```

Configureu el servidor web de manera que `/var/www/mrbs` és l'arrel del document de l'aplicació o s'exposa com una ruta dedicada.

!!! warning "Publica només el directori de l'aplicació"

    La versió conté scripts de base de dades i fitxers de projecte fora `web/`. No cal que siguin accessibles al públic.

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

    Revisió `grant.pg.sql` si el compte de la base de dades en temps d'execució necessita permisos explícits.

Els scripts d'esquema utilitzen el `mrbs_` prefix de taula. Si canvies `$db_tbl_prefix`, apliqueu el mateix prefix de manera coherent a l'esquema.

## 3. Creeu la configuració

Copieu el fitxer de mostra:

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Edita `config.inc.php` i establiu almenys la zona horària i la connexió a la base de dades:

```php
$timezone = "Europe/Berlin";

$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
$db_login = "mrbs";
$db_password = "replace-this-password";
$db_tbl_prefix = "mrbs_";
```

Per a PostgreSQL, utilitzeu:

```php
$dbsys = "pgsql";
```

Mantenir `config.inc.php` només llegible pel compte del servidor web i els administradors de confiança perquè conté credencials.

## 4. Obriu MRBS

Visiteu l'URL configurat, per exemple:

```text
https://rooms.example.org/
```

Amb el valor predeterminat `db` mètode d'autenticació, MRBS us demana que creeu el primer administrador. Continuar amb [Primera configuració](first-setup.md).

## Propietat de la configuració

No editeu `systemdefaults.inc.php` o `areadefaults.inc.php`. Copieu només la configuració que necessiteu anul·lar `config.inc.php`.

Aquesta separació és important durant les actualitzacions:

- `systemdefaults.inc.php` conté els valors predeterminats de l'aplicació;
- `areadefaults.inc.php` conté els valors predeterminats per a les àrees de nova creació;
- `config.inc.php` conté les substitucions específiques de la instal·lació.