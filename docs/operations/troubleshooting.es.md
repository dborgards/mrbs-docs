# Solución de problemas

Parta del síntoma y compruebe la capa correspondiente sin exponer credenciales.

## Página vacía o error del servidor

Revisar los registros del servidor web y PHP, la versión, las extensiones, los
permisos y la sintaxis:

```console
php -l config.inc.php
```

## Error de base de datos

Comprobar `$dbsys`, host, puerto, nombre, usuario, contraseña y prefijo.
Confirmar que está cargado el controlador PDO correcto y que la base es
accesible.

## Error de inicio de sesión

Comprobar `$auth["session"]`, `$auth["type"]`, TLS, filtros, grupos, roles,
atributos y extensiones PHP. Mantener un procedimiento de recuperación para
administradores.

### [Sesiones con cookies](../admin-guide/config-file.md#session-cookie)

Ahora se aplica `$auth['session_cookie']['include_ip']`. Con el valor
predeterminado (`true`), al cambiar de dirección IP hay que volver a iniciar
sesión. Usar `false` solo si los cambios frecuentes dificultan el acceso.

### [Restablecer contraseña](../authentication/database.md)

Con `db`, para restablecer la contraseña se necesita la URL pública completa en
`$url_base`, incluidos el protocolo, el servidor y la ruta de instalación. De lo
contrario, se oculta el enlace y la solicitud vuelve al inicio de sesión.

```php
$url_base = "https://example.org/mrbs";
```

## Importar un calendario por URL

Usar la URL HTTP o HTTPS final. El nombre del servidor debe resolverse solo en
direcciones IP públicas y el servidor web debe poder conectarse directamente.
MRBS no sigue redirecciones.

Para un calendario de la intranet o de una dirección privada, descargarlo e
importarlo como archivo.

## Horas incorrectas

Revisar la zona horaria de sala, área e instalación y los cambios de horario de
verano. La referencia es la zona de las salas.

## El correo no llega

Compruebe evento y rol destinatario, después remitente, backend, SMTP,
autenticación, TLS y registros. Pruebe por separado crear, cambiar y eliminar.

## Un cambio no tiene efecto

Causas frecuentes: archivo equivocado, valores para áreas nuevas en vez del
área existente, sitio multisitio incorrecto, caché de PHP o una asignación
posterior.

## Recopilar diagnósticos

Anote versiones de MRBS y PHP, tipo de base, extensiones, error exacto, página y
reproducción mínima. Quite credenciales, sesiones, correos y datos privados.
