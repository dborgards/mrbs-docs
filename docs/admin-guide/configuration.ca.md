# Configuració

MRBS carrega els valors predeterminats des de l'aplicació i, a continuació, aplica substitucions específiques de la instal·lació.

## Fitxers de configuració

| Fitxer | Propòsit | Editar directament? |
| --- | --- | --- |
| `config.inc.php` | Configuració i secrets específics del lloc | Sí |
| `config.inc.php-sample` | Punt de partida per a una nova configuració | Copia-ho |
| `systemdefaults.inc.php` | Valors predeterminats de l'aplicació documentada | No |
| `areadefaults.inc.php` | Valors predeterminats per a les àrees de nova creació | No |

Per canviar una configuració, copieu l'assignació rellevant d'un fitxer predeterminat a `config.inc.php`i, a continuació, canvieu el valor copiat.

```php
// Copied from systemdefaults.inc.php and overridden for this site.
$default_view = "week";
```

!!! danger "No exposis la configuració"

    `config.inc.php` conté credencials de base de dades i possiblement correu o proveïdor d'identitat. Restringeix l'accés als fitxers i no cometi mai una configuració de producció.

## Configuració mínima

Normalment, una nova instal·lació requereix:

```php
$timezone = "Europe/Berlin";

$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
$db_login = "mrbs";
$db_password = "replace-this-password";
$db_tbl_prefix = "mrbs_";
```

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

## Aplica els canvis amb seguretat

1. Fes una còpia de seguretat `config.inc.php`.
2. Canvieu un grup relacionat de paràmetres.
3. Comproveu la sintaxi de PHP:

   ```console
   php -l config.inc.php
   ```

4. Prova com a administrador, usuari normal i visitant tancat.
5. Manteniu les credencials fora dels registres, les captures de pantalla i els informes de problemes.

Utilitza el [referència de configuració](../reference/configuration.md) per trobar el grup adequat de paràmetres. Per obtenir un flux de treball complet de configuració i manteniment, vegeu [`config.inc.php` en profunditat](config-file.md).