# Configuració

MRBS carrega els valors predeterminats des de l'aplicació i, a continuació, aplica substitucions específiques de la instal·lació.

## Fitxers de configuració

| Fitxer | Propòsit | Editar directament? |
| --- | --- | --- |
| `config.inc.php` | Configuració i secrets específics del lloc | Sí |
| `config.inc.php-sample` | Punt de partida per a una configuració nova | Copieu-lo |
| `systemdefaults.inc.php` | Valors predeterminats documentats de l'aplicació | No |
| `areadefaults.inc.php` | Valors predeterminats per a les àrees de nova creació | No |

Per canviar un paràmetre, copieu l'assignació corresponent del fitxer de valors predeterminats a `config.inc.php` i modifiqueu-ne el valor.

```php
// Copied from systemdefaults.inc.php and overridden for this site.
$default_view = "week";
```

!!! danger "No exposeu la configuració"

    `config.inc.php` conté credencials de la base de dades i, possiblement, del correu o del proveïdor d'identitat. Restringiu l'accés al fitxer i no incorporeu mai una configuració de producció al repositori.

## Configuració mínima

Normalment, una nova instal·lació requereix:

```php
$timezone = "Europe/Berlin";

$url_base = "https://example.org/mrbs";
$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = "mrbs_";
```

Deseu `$db_login` i `$db_password` en un fitxer fora de l’arrel web. Incloeu-lo a [`config.inc.php`](../getting-started/installation.md) amb un camí absolut.

[Restableix la contrasenya](../authentication/database.md) · `db` / `$url_base`

## Valors predeterminats del sistema i de l'àrea

Els valors predeterminats del sistema s'apliquen globalment tret que s'anul·lin. Els valors predeterminats de l'àrea inicialitzen nous registres d'àrea.

Per a les àrees existents, utilitzeu la interfície d'administració. Aquesta és una font habitual de confusió: canviar una àrea per defecte no reescriu els registres de la base de dades existents.

## Organitzeu les substitucions locals

Mantingueu les substitucions relacionades juntes:

```php
/******************
 * Authentication
 ******************/
$auth["type"] = "db";
$auth["session"] = "php";

/********
 * Email
 ********/
$mail_settings['admin_backend'] = 'smtp';
$smtp_settings['host'] = 'mail.example.org';
```

Afegiu un motiu breu per a configuracions no òbvies. Eviteu copiar tot el fitxer predeterminat perquè això fa que les actualitzacions futures siguin més difícils de revisar.

## Aplicació segura dels canvis

1. Feu una còpia de seguretat de `config.inc.php`.
2. Modifiqueu un únic grup de paràmetres relacionats.
3. Comproveu la sintaxi de PHP:

   ```console
   php -l config.inc.php
   ```

4. Feu proves com a administrador, com a usuari normal i sense iniciar sessió.
5. Manteniu les credencials fora dels registres, les captures de pantalla i els informes de problemes.

Utilitzeu la [referència de configuració](../reference/configuration.md) per trobar el grup de paràmetres adequat. Per consultar el procés complet de configuració i manteniment, vegeu [`config.inc.php` en profunditat](config-file.md).
