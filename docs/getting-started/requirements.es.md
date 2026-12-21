# Requisitos

MRBS 1.14.0 es una aplicación PHP con MySQL, MariaDB o PostgreSQL.

## Plataforma compatible

| Componente | Mínimo | Recomendado |
| --- | --- | --- |
| PHP | 7.2.5 | Una versión de PHP con soporte vigente |
| MySQL | 5.5.3 | 5.7.5 o posterior |
| MariaDB | Versión compatible con MySQL | 10.0.2 o posterior |
| PostgreSQL | 8.2 | Una versión con soporte vigente |
| Navegador | Navegador moderno | JavaScript activado |

MRBS funciona con cualquier servidor compatible con PHP, como Apache, nginx
con PHP-FPM e IIS.

!!! note "Alcance de versión"

    Estos requisitos corresponden a MRBS 1.14.0. Los proveedores del sistema y
    base pueden exigir versiones posteriores.

Windows (`ext`, `nw`) · PHP 8.1.29+ / 8.2.20+ / 8.3.8+ / 8.4+ · [`AUTHENTICATION.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.0/AUTHENTICATION.md)

## Extensiones PHP

| Extensión | Estado | Finalidad |
| --- | --- | --- |
| `iconv` | Obligatoria | Conversión de caracteres e internacionalización |
| `pdo_mysql` | Obligatoria para MySQL/MariaDB | Conexión a la base |
| `pdo_pgsql` | Obligatoria para PostgreSQL | Conexión a la base |
| `intl` | Recomendada | Formato y ordenación localizados |
| `mbstring` | Recomendada | Cadenas multibyte |

LDAP e IMAP necesitan además sus extensiones PHP.

```console
php --version
php --modules
```

El servidor web puede usar otra instalación de PHP. Después de configurar
MRBS, la página administrativa **Ayuda** muestra la versión y extensiones
realmente utilizadas.

## Acceso a la base

Cree una base vacía, una cuenta de ejecución y credenciales con derechos para
cambiar el esquema durante instalación y actualizaciones. La cuenta de
actualización puede ser independiente. Haga siempre una copia antes.

## Antes de continuar

Conozca zona horaria, sistema, host, nombre, usuario, contraseña, URL pública y
[método de autenticación](../authentication/index.md).

Continúe con la [instalación](installation.md).
