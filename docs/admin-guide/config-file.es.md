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

Use booleanos reales, no cadenas:

```php
$mail_settings['disabled'] = false;   // Correcto
$mail_settings['disabled'] = "false"; // Incorrecto: cadena no vacía
```

Las matrices pueden usar cualquiera de las sintaxis admitidas por PHP:

```php
$auth['admin'] = array('alice', 'bob');
$report_open_areas = [1, 3];
```

Termine las instrucciones con `;` y no añada `?>`.

## Configuración mínima

```php
$timezone = 'Europe/Madrid';
$url_base = "https://example.org/mrbs";
$dbsys = 'mysql';
$db_host = 'localhost';
$db_database = 'mrbs';
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = 'mrbs_';
$db_persist = false;
```

Guarde `$db_login` y `$db_password` en un archivo fuera de la raíz web. Inclúyalo
en [`config.inc.php`](../getting-started/installation.md) con una ruta absoluta.

Para PostgreSQL, usar `$dbsys = 'pgsql';`. El prefijo debe coincidir con el
esquema. `127.0.0.1` fuerza TCP cuando MySQL interpreta `localhost` como socket.

## Configuración de la base

### Elegir la base

Para MySQL o MariaDB:

```php
$dbsys = 'mysql';
```

Para PostgreSQL:

```php
$dbsys = 'pgsql';
```

### Comportamiento de conexión

En MySQL, `localhost` puede seleccionar un socket Unix. Use `127.0.0.1` para
forzar TCP. Un puerto no estándar se indica por separado:

```php
$db_host = '127.0.0.1';
$db_port = 3306;
```

PostgreSQL puede seleccionar un esquema:

```php
$db_schema = 'public';
```

El prefijo debe coincidir con el esquema instalado:

```php
$db_tbl_prefix = 'mrbs_';
```

Active conexiones persistentes solo después de medir y revisar transacciones
y bloqueos.

## URL y proxy inverso

Con `db`, para restablecer la contraseña se necesita la URL pública completa en
`$url_base`, incluidos el protocolo, el servidor y la ruta de instalación. De lo
contrario, se oculta el enlace y la solicitud vuelve al inicio de sesión.

MRBS suele deducir su URL. Detrás de un proxy o prefijo, copiar desde
`systemdefaults.inc.php` los ajustes de URL necesarios. Probar redirecciones,
enlaces de correo, iCalendar, quiosco, multisitio y HTTPS.

[Restablecer contraseña](../authentication/database.md)

## Autenticación y sesiones

```php
$auth['type'] = 'db';
$auth['session'] = 'php';
$auth['deny_public_access'] = true;
$auth['admin_must_obey_policies'] = true;
```

No conservar usuarios de ejemplo. Probar usuario normal, administrador y
visitante sin sesión. Véase
[Autenticación](../authentication/index.md).

Un sistema externo requiere sus propios ajustes, por ejemplo:

```php
$auth['type'] = 'ldap';
$auth['session'] = 'php';
```

```php
$auth['session_php']['user_refresh_interval'] = 24 * 3600;
$auth['session_php']['use_internal_php_handler'] = false;
```

De forma predeterminada, la primera solicitud después de 24 horas actualiza el
perfil. El intervalo 0 desactiva la comprobación. Con el gestor interno de PHP,
MRBS no cifra las sesiones.

### Sesiones con cookies {#session-cookie}

`$auth['session'] = 'cookie'`

Si falta `$auth['session_cookie']['secret']`, está vacío o conserva el antiguo
valor predeterminado, MRBS genera una clave de firma aleatoria y la guarda en la
base de datos. Los usuarios deben volver a iniciar sesión.

Ahora se aplica `$auth['session_cookie']['include_ip']`. Con el valor
predeterminado (`true`), al cambiar de dirección IP hay que volver a iniciar
sesión. Usar `false` solo si los cambios frecuentes dificultan el acceso.

## Control de acceso

Revise conjuntamente acceso público, informes, quiosco y privacidad:

```php
$auth['deny_public_access'] = true;
$auth['only_admin_can_book'] = false;
$auth['admin_must_obey_policies'] = true;
```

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

Mantenga la verificación de certificados y proteja las credenciales. Véase
[Notificaciones por correo](email.md).

## Idioma y textos locales

```php
$default_language_tokens = 'es';
```

Personalice etiquetas sin modificar `web/lang/lang.*`:

```php
$vocab_override['es']['mrbs'] = 'Reserva de recursos';
```

`$vocab_override` evita modificar archivos `lang.*`. Véase
[Textos y traducciones](text-and-translations.md).

## Campos personalizados

Los campos de base de datos propios pueden etiquetarse y configurarse:

```php
$vocab_override['es']['room.coffee_machine'] = 'Cafetera';
$select_options['entry.catering'] = array(
    'c' => 'Café',
    's' => 'Bocadillos'
);
$is_mandatory_field['entry.catering'] = true;
```

Cree primero las columnas. Una columna propia de `entry` requiere otra
idéntica en `repeat`.

Véase [Campos personalizados](custom-fields.md) para tipos, esquema, validación
y privacidad.

## Incluir secretos

Los secretos deben quedar fuera de la raíz web y cargarse con una ruta
absoluta:

```php
require '/etc/mrbs/database-secrets.php';
```

El archivo debe quedar fuera de la raíz web. También se pueden leer variables
de entorno de forma explícita:

```php
$db_password = getenv('MRBS_DB_PASSWORD');
```

Compruebe que una variable de entorno obligatoria no esté vacía.

## Multisitio

En multisitio, cada sitio necesita como mínimo un prefijo de tablas distinto:

```php
$multisite = true;
$db_tbl_prefix = 'madrid_';
```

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

Mantenga el archivo corto y agrupe sus ajustes:

```php
<?php
declare(strict_types=1);
namespace MRBS;

// Zona horaria
$timezone = 'Europe/Madrid';
$url_base = "https://example.org/mrbs";

// Base de datos
$dbsys = 'mysql';

// Autenticación
$auth['type'] = 'db';
$auth['session'] = 'php';
```

Comente el motivo de los valores no evidentes.
