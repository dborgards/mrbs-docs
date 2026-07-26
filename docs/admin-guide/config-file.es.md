# `config.inc.php` en detalle

`web/config.inc.php` es el archivo propio de cada instalación. Contiene reglas
locales y normalmente secretos. Forma parte del entorno operativo, no del
código de la aplicación.

## Crear el archivo

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Partir siempre del ejemplo de la misma versión MRBS.

## Orden de carga

MRBS carga los valores globales, los valores para áreas nuevas,
`config.inc.php`, la configuración del sitio y finalmente las validaciones.
Una asignación posterior sustituye a una anterior.

```mermaid
flowchart LR
  System[Valores globales] --> Area[Áreas nuevas]
  Area --> Local[config.inc.php]
  Local --> Site[Configuración del sitio]
  Site --> Check[Validación]
```

Las áreas existentes se editan desde **Salas** y se almacenan en la base.

## Sintaxis PHP

```php
$timezone = 'Europe/Madrid';
$default_view = 'week';
$kiosk_mode_enabled = false;
$search['count'] = 30;
```

Usar booleanos reales, terminar las instrucciones con `;` y no añadir `?>`.

## Configuración mínima

```php
$timezone = 'Europe/Madrid';
$dbsys = 'mysql';
$db_host = 'localhost';
$db_database = 'mrbs';
$db_login = 'mrbs';
$db_password = 'sustituir-esta-contraseña';
$db_tbl_prefix = 'mrbs_';
$db_persist = false;
```

Para PostgreSQL, usar `$dbsys = 'pgsql';`. El prefijo debe coincidir con el
esquema. `127.0.0.1` fuerza TCP cuando MySQL interpreta `localhost` como socket.

## Configuración de la base

### Elegir la base

Use `$dbsys = 'mysql'` para MySQL/MariaDB y `'pgsql'` para PostgreSQL.

### Comportamiento de conexión

Un puerto no estándar se indica con `$db_port`; PostgreSQL puede usar
`$db_schema`. Active conexiones persistentes solo después de medir y revisar
transacciones y bloqueos.

## URL y proxy inverso

MRBS suele deducir su URL. Detrás de un proxy o prefijo, copiar desde
`systemdefaults.inc.php` los ajustes de URL necesarios. Probar redirecciones,
enlaces de correo, iCalendar, quiosco, multisitio y HTTPS.

## Autenticación y sesiones

```php
$auth['type'] = 'db';
$auth['session'] = 'php';
$auth['deny_public_access'] = true;
$auth['admin_must_obey_policies'] = true;
```

No conservar usuarios de ejemplo. Probar usuario normal, administrador y
visitante sin sesión.

## Control de acceso

Revise conjuntamente acceso público, informes, quiosco y privacidad.
`$auth['only_admin_can_book']` puede limitar las reservas a administradores.

## Calendario e interfaz

```php
$default_view = 'week';
$weekstarts = 1;
$display_mincals = true;
```

Los formatos dependen de la configuración regional. Copie la entrada completa
de `$datetime_formats` si la modifica.

## Políticas de reserva

Las políticas de áreas existentes se administran en la interfaz. Agrupar los
límites globales y documentar su motivo:

```php
$max_per_interval_global_enabled['future'] = true;
$max_per_interval_global['future'] = 20;
```

## Correo

```php
$mail_settings['admin_backend'] = 'smtp';
$mail_settings['from'] = 'mrbs@example.org';
$smtp_settings['host'] = 'mail.example.org';
$smtp_settings['port'] = 587;
$smtp_settings['secure'] = 'tls';
```

Mantener la verificación de certificados y proteger las credenciales.

## Idioma y textos locales

```php
$default_language_tokens = 'es';
$vocab_override['es']['mrbs'] = 'Reserva de recursos';
$vocab_override['es']['room.coffee_machine'] = 'Cafetera';

$select_options['entry.catering'] = array(
    'c' => 'Café',
    's' => 'Bocadillos'
);
$is_mandatory_field['entry.catering'] = true;
```

`$vocab_override` evita modificar archivos `lang.*`. Véase
[Textos y traducciones](text-and-translations.md).

## Campos personalizados

Crear primero las columnas. Una columna propia de `entry` requiere otra
idéntica en `repeat`.

Véase [Campos personalizados](custom-fields.md) para tipos, esquema, validación
y privacidad.

## Incluir secretos

Los secretos deben quedar fuera de la raíz web y cargarse con una ruta
absoluta:

```php
require '/etc/mrbs/database-secrets.php';
```

El archivo debe quedar fuera de la raíz web. Compruebe también que una variable
de entorno obligatoria no esté vacía.

## Multisitio

En multisitio, cada sitio necesita como mínimo un prefijo de tablas distinto.
Autenticación, correo y tema pueden variar. Véase
[Multisitio](../operations/multisite.md).

## Depuración

Active la depuración solo temporalmente y mantenga:

```php
$auth['log_credentials'] = false;
```

## Mantenimiento durante actualizaciones

Al actualizar, partir del ejemplo nuevo, comparar los ajustes anteriores y
transferir solo los necesarios.

## Lista de validación

```console
php -l /var/www/mrbs/config.inc.php
```

Probar después base, zonas horarias, acceso, permisos, reservas, correo,
informes, exportación, quiosco y multisitio. Los registros no deben contener
contraseñas ni datos privados.

## Organización recomendada

Mantenga el archivo corto, agrupe zona horaria, base, autenticación y
modificaciones, y comente el motivo de valores no evidentes.
