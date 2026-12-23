# Actualización

Una actualización MRBS debe planificarse como cambio de aplicación y base.

## Antes

1. Leer las notas de todas las versiones atravesadas.
2. Respaldar la base y verificar su restauración.
3. Guardar `config.inc.php`, temas, FAQ y cambios locales.
4. Registrar la configuración de PHP, base, autenticación y correo.
5. Programar mantenimiento para producción.

!!! warning

    No sobrescriba la instalación suponiendo que sobrevivirán los cambios.
    Compare con el nuevo ejemplo y vuelva a aplicar solo las sustituciones
    intencionadas.

## 1.14.1 → 1.14.2 {#cookie-upgrade}

[Notas de MRBS 1.14.2](../reference/release-notes.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

[Sesiones con cookies](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

- Si falta `$auth['session_cookie']['secret']`, está vacío o conserva el antiguo
  valor predeterminado, MRBS genera una clave de firma aleatoria y la guarda en
  la base de datos. Los usuarios deben volver a iniciar sesión.
- Ahora se aplica `$auth['session_cookie']['include_ip']`. Con el valor
  predeterminado (`true`), al cambiar de dirección IP hay que volver a iniciar
  sesión. Usar `false` solo si los cambios frecuentes dificultan el acceso.

## 1.14.0 → 1.14.1 {#calendar-url}

**Importar un calendario por URL**

Usar la URL HTTP o HTTPS final. El nombre del servidor debe resolverse solo en
direcciones IP públicas y el servidor web debe poder conectarse directamente.
MRBS no sigue redirecciones.

Para un calendario de la intranet o de una dirección privada, descargarlo e
importarlo como archivo.

## 1.13.x → 1.14.0

- Elimine cualquier copia antigua de `checklang.php` del directorio web. Ejecute
  [`check_language.php`](../admin-guide/text-and-translations.md) en una copia de
  prueba. Solo pueden acceder los administradores incluidos en
  `$auth['check_language_users']`.
- El método [`config`](../authentication/index.md) ya no incluye cuentas de
  ejemplo. Defina sus propios usuarios en `$auth['user']` en el archivo
  `config.inc.php`.
- Por defecto, la autenticación [LDAP](../authentication/ldap.md) con contraseña
  requiere LDAPS o StartTLS. Si falla StartTLS, siempre se rechaza la conexión.
- [POP3](../authentication/external.md#pop3) con USER/PASS requiere por defecto
  una conexión cifrada.
- [SMTP](../admin-guide/email.md) con autenticación requiere TLS por defecto. Si
  `$smtp_settings['secure']` está vacío, se usa STARTTLS.

!!! warning

    Mantenga desactivadas estas excepciones. Activarlas puede exponer las
    contraseñas en la red.

    ```php
    $ldap_allow_insecure_auth = false;
    $pop3_allow_insecure_auth = false;
    $smtp_settings['allow_insecure_auth'] = false;
    ```

## 1.12.x → 1.13.x

Con `db`, para restablecer la contraseña se necesita la URL pública completa en
`$url_base`, incluidos el protocolo, el servidor y la ruta de instalación. De lo
contrario, se oculta el enlace y la solicitud vuelve al inicio de sesión.

```php
$url_base = "https://example.org/mrbs";
```

- Con `ext` y `nw`, pasar los argumentos que contienen espacios en un array. Las
  cadenas se dividen por espacios en blanco aunque se usen comillas.
- Al exportar a CSV se antepone un apóstrofo a los textos que empiezan por `=`,
  `+`, `-`, `@`, `TAB`, `CR`. Los números no cambian. Comprobar las importaciones
  posteriores.
- Eliminar `$clipped`. La vista mensual sigue usando `$clipped_month`.

[Programa externo](../authentication/external.md) · [Búsqueda e informes](../user-guide/search-and-reports.md)

## Sustituir archivos

Instalar el contenido de `web/` en un directorio nuevo. Al sobrescribir el
anterior pueden quedar archivos obsoletos.

En particular:

- partir del nuevo `config.inc.php-sample`;
- trasladar valores necesarios de la antigua `config.inc.php`;
- volver a aplicar temas y FAQ deliberadamente; y
- no sustituir nuevos valores predeterminados por copias antiguas.

## Actualizar la base

El esquema estándar sigue en la versión 82. No volver a importar los scripts de
instalación en una base existente.

MRBS actualiza esquemas históricos compatibles al primer inicio. Puede pedir
credenciales con permisos para alterar tablas.

Use una cuenta de actualización si la cuenta de ejecución no puede modificar
el esquema.

## Verificación

Comprobar el servidor y la ruta del enlace de restablecimiento recibido por
correo. Reservar la misma sala a la misma hora desde dos sesiones simultáneas.
Solo una reserva debe aceptarse.

Al mover una reserva, comprobar la sala de origen y la de destino. Cambiar una
reserva demasiado larga de un tipo exento a uno restringido y comprobar que
reaparece el aviso de duración.

Pruebe:

- inicio y cierre de sesión;
- acceso administrativo;
- vistas día, semana y mes;
- crear, editar y eliminar;
- reservas periódicas;
- aprobación e inscripción;
- búsqueda, informes y exportación;
- correo; y
- LDAP, SAML o acceso mediante CMS.

Compruebe en **Ayuda** las versiones MRBS y de esquema esperadas.

## Reversión

Requiere los archivos anteriores y una copia compatible de la base. Restaurar
solo archivos puede conectar la aplicación antigua a un esquema nuevo.
