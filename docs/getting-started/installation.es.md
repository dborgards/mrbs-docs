# Instalación

Una instalación de MRBS consta de archivos de aplicación, tablas de base de
datos y configuración local.

## 1. Instalar los archivos

Descomprimir MRBS 1.14.0 fuera de la raíz web y publicar únicamente el
contenido de `web/`:

```console
curl -fL https://github.com/meeting-room-booking-system/mrbs-code/archive/refs/tags/v1.14.0.tar.gz -o mrbs-1.14.0.tar.gz
tar -xzf mrbs-1.14.0.tar.gz
cd mrbs-code-1.14.0
cp -R web /var/www/mrbs
```

!!! warning "Publicar solo la aplicación"

    Los scripts de base, pruebas y archivos de proyecto fuera de `web/` no
    deben ser públicos.

## 2. Crear la base de datos

=== "MySQL o MariaDB"

    ```console
    mysqladmin create mrbs
    mysql mrbs < tables.my.sql
    ```

=== "PostgreSQL"

    ```console
    createdb -E UTF8 -T template0 mrbs
    psql -a -f tables.pg.sql mrbs
    ```

    Revise `grant.pg.sql` si la cuenta necesita permisos explícitos.

Los scripts usan de forma predeterminada el prefijo `mrbs_`. Si cambia
`$db_tbl_prefix`, aplique el mismo prefijo de forma coherente al esquema.

## 3. Crear la configuración

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Configurar como mínimo la zona horaria y la base:

```php
$timezone = "Europe/Madrid";
$url_base = "https://salas.example.org";
$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = "mrbs_";
```

Guarde `$db_login` y `$db_password` en un archivo fuera de la raíz web. Inclúyalo
en `config.inc.php` con una ruta absoluta.

`/etc/mrbs/database-secrets.php`

```php
<?php
$db_login = "mrbs";
$db_password = "sustituir-esta-contraseña";
```

Para PostgreSQL, use:

```php
$dbsys = "pgsql";
```

Limite la lectura de ambos archivos a la cuenta del servidor web y a los
administradores de confianza.

Con `db`, para restablecer la contraseña se necesita la URL pública completa en
`$url_base`, incluidos el protocolo, el servidor y la ruta de instalación. De lo
contrario, se oculta el enlace y la solicitud vuelve al inicio de sesión.

## 4. Abrir MRBS

Visite la URL configurada, por ejemplo:

```text
https://salas.example.org/
```

Con `db`, MRBS solicita el primer administrador.
Continúe con la [configuración inicial](first-setup.md).

## Responsabilidad de la configuración

No modificar `systemdefaults.inc.php` ni `areadefaults.inc.php`; copiar a
`config.inc.php` las asignaciones que deban cambiarse.

- `systemdefaults.inc.php` contiene valores de la aplicación;
- `areadefaults.inc.php` valores para áreas nuevas;
- `config.inc.php` sustituciones del sitio.
