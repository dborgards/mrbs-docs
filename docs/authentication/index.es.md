# Elegir un método de autenticación

MRBS separa:

1. el **método de sesión**, que obtiene y conserva la identidad;
2. el **método de autenticación**, que verifica al usuario.

```php
$auth["session"] = "php";
$auth["type"] = "db";
```

[Sesiones con cookies](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

## Niveles de acceso

MRBS distingue usuarios desconocidos, autenticados y administradores. La
autenticación establece la identidad; el backend o la configuración asignan el
nivel.

## Métodos disponibles en 1.14.2

| Método | Cuándo usarlo |
| --- | --- |
| `db` | MRBS gestiona sus propios usuarios |
| `db_ext` | Los usuarios están en otra base SQL |
| `ldap` | Existe LDAP o Active Directory |
| `imap`, `imap_php`, `pop3` | Un servidor de correo verifica credenciales |
| `cas`, `saml` | La organización dispone de inicio de sesión único |
| `joomla`, `wordpress`, `wix` | Se reutiliza la identidad de otro sitio |
| `config` | Basta una lista local muy pequeña |
| `ext` | Un programa externo de confianza verifica |
| `nw` | NetWare |
| `auth_basic` | Apache (`$auth['auth_basic']['passwd_file']`) |
| `crypt` | `$auth['crypt']['passwd_file']` |
| `idcheck` | mod_idcheck (`remote_user`) |
| `none` | No se desea verificar credenciales |

El método `config` ya no incluye cuentas de ejemplo. Defina sus propios usuarios
en `$auth['user']` en el archivo `config.inc.php`.

[POP3](external.md#pop3) con USER/PASS requiere por defecto una conexión cifrada.

!!! warning

    No elija un método solo porque sea fácil de activar. Considere propiedad de
    contraseñas, ciclo de cuentas, transporte, administradores y recuperación.

## Guía de decisión

Para una instalación independiente, empezar por la
[autenticación por base de datos](database.md). Para un directorio gestionado,
use [LDAP](ldap.md), y para SSO los
[proveedores externos](external.md). Evite `config` a gran escala y use `none`
solo para acceso deliberadamente abierto.

## Probar antes del despliegue

Pruebe inicio correcto e incorrecto, cierre, caducidad, cuentas deshabilitadas,
administradores y caída del proveedor. Documente una vía de recuperación.
