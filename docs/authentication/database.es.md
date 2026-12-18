# Autenticación por base de datos

El método `db` guarda usuarios, hashes de contraseña, campos de perfil y
niveles de acceso en la base MRBS.

```php
$auth["type"] = "db";
$auth["session"] = "php";
```

## Primer administrador

En una instalación vacía, MRBS solicita la primera cuenta administrativa.
Después, los administradores gestionan usuarios desde la interfaz web.

## Administración de usuarios

Este método permite:

- crear y eliminar usuarios;
- asignar niveles administrativos;
- cambiar y restablecer contraseñas;
- usar campos como nombre mostrado y correo; y
- proteger campos frente a cambios del usuario.

Campos protegidos por defecto:

```php
$auth['db']['protected_fields'] = array(
    'level',
    'name',
    'display_name'
);
```

Esta opción exige direcciones de correo únicas. Comprobar si hay duplicados antes
de activarla.

```php
$auth['db']['unique_email'] = true;
```

La opción está desactivada por defecto. Se ignoran las mayúsculas y minúsculas. En
Gmail también se ignoran los puntos antes de @ y se consideran equivalentes
gmail.com y googlemail.com. Al restablecer la contraseña de una cuenta no se
permite repetir la de otra con el mismo correo.

## Restablecer contraseña

Con `db`, para restablecer la contraseña se necesita la URL pública completa en
`$url_base`, incluidos el protocolo, el servidor y la ruta de instalación. De lo
contrario, se oculta el enlace y la solicitud vuelve al inicio de sesión.

```php
$url_base = "https://example.org/mrbs";
```

Requiere un correo válido y envío saliente bien configurado. La clave tiene
vida limitada:

```php
$auth['db']['reset_key_expiry'] = 60 * 60 * 24;
```

Pruebe el flujo completo antes de depender de él para recuperar cuentas.

Comprobar que el enlace del correo apunta al sitio público incluso detrás de un
proxy. No copiar cabeceras de la solicitud en la configuración. Probar el enlace
sin iniciar sesión.

## Eliminar usuarios

MRBS puede impedir borrar usuarios mencionados en reservas:

```php
$auth['db']['prevent_deletion_of_users_in_bookings'] = true;
```

Así se preservan atribución e informes. Decida según la política de retención y
privacidad si conservar la cuenta o eliminar datos personales.

## Recomendaciones operativas

- Dar una cuenta individual a cada persona.
- No compartir credenciales administrativas.
- Proteger el correo de restablecimiento.
- Revisar periódicamente los administradores.
- Respaldar la base, que contiene todo el almacén de identidades.
