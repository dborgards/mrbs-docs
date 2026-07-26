# `config.inc.php` en profunditat

`web/config.inc.php` és el fitxer de configuració propietat de la instal·lació per a MRBS. Conté un comportament específic del lloc i normalment conté secrets. Tracteu-lo com una configuració de producció, no com un fitxer font de l'aplicació.

## Creeu el fitxer

vaixells MRBS `web/config.inc.php-sample`, però deliberadament no envia cap actiu `config.inc.php`.

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Comenceu amb la mostra de la mateixa versió de MRBS. No porteu cap mostra antiga sense canvis.

## Com es carrega la configuració

El bootstrap compartit carrega la configuració en aquest ordre:

1. `systemdefaults.inc.php`
2. `areadefaults.inc.php`
3. `config.inc.php`
4. `site_config.inc`
5. validació interna i gestió de compatibilitat

Les assignacions posteriors anul·len les anteriors. Per això un curt `config.inc.php` pot substituir els valors predeterminats de l'aplicació sense modificar els fitxers de llançament.

```mermaid
flowchart LR
  System[System defaults] --> Area[New-area defaults]
  Area --> Local[config.inc.php]
  Local --> Site[Site-specific config]
  Site --> Check[Validation and compatibility]
```

!!! important

    Els valors d'àrea ja emmagatzemats a la base de dades s'editen mitjançant **Habitacions**. Canviant `areadefaults.inc.php` o una anul·lació `config.inc.php` no reescriu les àrees existents.

## Sintaxi PHP

La configuració és PHP executable. Cada enunciat acaba amb un punt i coma. Les cadenes poden utilitzar cometes simples o dobles:

```php
$timezone = 'Europe/Berlin';
$default_view = "week";
$kiosk_mode_enabled = false;
$search["count"] = 30;
```

Utilitzeu booleans PHP reals, no cadenes:

```php
$mail_settings['disabled'] = false;   // Correct
$mail_settings['disabled'] = "false"; // Wrong: this is a non-empty string
```

Les matrius poden utilitzar qualsevol de les sintaxis de PHP compatibles:

```php
$auth['admin'] = array('alice', 'bob');
$report_open_areas = [1, 3];
```

No afegiu un tancament `?>` etiqueta. Pot introduir sortida accidental i trencar capçaleres o galetes.

## Configuració mínima

Un lloc nou normalment necessita una zona horària de la sala i una connexió a la base de dades:

```php
$timezone = 'Europe/Berlin';

$dbsys = 'mysql';
$db_host = 'localhost';
$db_database = 'mrbs';
$db_login = 'mrbs';
$db_password = 'replace-this-password';
$db_tbl_prefix = 'mrbs_';
$db_persist = false;
```

Utilitzeu la zona horària on es troben les habitacions. Pot diferir de la zona horària del servidor.

## Configuració de la base de dades

### Seleccioneu la base de dades

```php
$dbsys = 'mysql'; // MySQL or MariaDB
```

o:

```php
$dbsys = 'pgsql'; // PostgreSQL
```

### Comportament de connexió

`localhost` pot seleccionar un sòcol Unix en funció del controlador. Ús `127.0.0.1` per forçar TCP per a MySQL. Un port no estàndard es pot especificar per separat:

```php
$db_host = '127.0.0.1';
$db_port = 3306;
```

Les instal·lacions de PostgreSQL amb diversos esquemes poden establir:

```php
$db_schema = 'public';
```

El prefix de la taula ha de coincidir amb l'esquema instal·lat:

```php
$db_tbl_prefix = 'mrbs_';
```

Les connexions persistents estan desactivades per defecte. Activeu-los només després de mesurar una necessitat real i entendre la seva interacció amb les transaccions i els bloquejos.

## Configuració d'URL i proxy invers

MRBS normalment deriva el seu URL de la sol·licitud. Quan un servidor intermediari invers, un prefix de camí o una configuració d'amfitrió virtual inusual fa que això no sigui fiable, copieu la configuració de l'URL rellevant de `systemdefaults.inc.php` i establir una base pública explícita.

L'URL extern ha d'utilitzar l'esquema i l'amfitrió vist pels usuaris. Configureu el servidor intermediari per passar la informació de l'esquema i l'amfitrió de confiança, i rebutjar les capçaleres de l'amfitrió no fiables.

Després de canviar el comportament de l'URL, proveu:

- redireccions després d'iniciar sessió;
- enllaços al correu electrònic;
- URL d'iCalendar;
- enllaços de sortida del quiosc;
- enllaços multilloc; i
- Redireccions d'HTTP a HTTPS.

## Autenticació i sessions

L'autenticació verifica la identitat; el mètode de sessió l'obté i reté.

```php
$auth["type"] = "db";
$auth["session"] = "php";
```

Els sistemes externs afegeixen la seva pròpia configuració, per exemple:

```php
$auth["type"] = "ldap";
$auth["session"] = "php";
```

No copieu usuaris o contrasenyes de mostra a producció. Mapeja l'accés de l'administrador de manera explícita i prova un usuari normal i un administrador. Vegeu [Autenticació](../authentication/index.md).

## Control d'accés

Configuració a sota `$auth` controlar la visibilitat pública i el comportament de reserva privilegiat:

```php
$auth['deny_public_access'] = true;
$auth['only_admin_can_book'] = false;
$auth['admin_must_obey_policies'] = true;
```

Reviseu conjuntament la configuració relacionada. Un calendari públic, un informe públic, un quiosc i una reserva privada poden exposar informació diferent.

## Calendari i interfície

Les substitucions globals comunes inclouen:

```php
$default_view = 'week';
$weekstarts = 1;                 // Monday
$display_mincals = true;
$show_timeline = true;
$kiosk_mode_enabled = false;
```

El format de data i hora és conscient de la configuració regional. Copieu el rellevant complet `$datetime_formats` entrada quan anul·leu un format en lloc de reconstruir-lo parcialment.

## Normes de reserva

Moltes regles de reserva pertanyen a una àrea i s'administren a la base de dades. La configuració global pot imposar límits a diferents àrees o restringir les capacitats.

Manteniu les substitucions de polítiques en una secció clarament etiquetada i documenteu el motiu empresarial:

```php
// Facilities policy: every user may hold at most 20 future bookings.
$max_per_interval_global_enabled['future'] = true;
$max_per_interval_global['future'] = 20;
```

Proveu les reserves recurrents, de diversos dies i d'administrador al límit de la política.

## Correu electrònic

Trieu un backend i configureu el remitent, els destinataris, els esdeveniments i el transport:

```php
$mail_settings['admin_backend'] = 'smtp';
$mail_settings['from'] = 'mrbs@example.org';
$mail_settings['booker'] = true;

$smtp_settings['host'] = 'mail.example.org';
$smtp_settings['port'] = 587;
$smtp_settings['auth'] = true;
$smtp_settings['secure'] = 'tls';
$smtp_settings['username'] = 'mrbs@example.org';
$smtp_settings['password'] = 'replace-this-password';
```

Mantenir activada la verificació del certificat. Vegeu [Notificacions per correu electrònic](email.md).

## Llengua i redacció local

Establiu un idioma predeterminat fix només quan la negociació del navegador no sigui adequada:

```php
$default_language_tokens = 'de';
```

Substituïu etiquetes individuals sense editar-les `web/lang/lang.*`:

```php
$vocab_override['en']['mrbs'] = 'Resource Booking';
$vocab_override['de']['mrbs'] = 'Ressourcenbuchung';
$vocab_override['fr']['mrbs'] = 'Réservation de ressources';
$vocab_override['es']['mrbs'] = 'Reserva de recursos';
```

Utilitzant `$vocab_override` conserva la redacció local durant les actualitzacions. El flux de treball complet està cobert [Text i traduccions](text-and-translations.md).

## Camps personalitzats

Les columnes de base de dades personalitzades es poden etiquetar i donar forma mitjançant la configuració:

```php
$vocab_override['en']['room.coffee_machine'] = 'Coffee machine';
$select_options['entry.catering'] = array(
    'c' => 'Coffee',
    's' => 'Sandwiches',
    'h' => 'Hot lunch'
);
$is_mandatory_field['entry.catering'] = true;
$is_private_field['entry.refreshments'] = true;
```

Els canvis a la base de dades s'han de completar primer. An `entry` La columna personalitzada requereix una columna idèntica `repeat`. Vegeu [Camps personalitzats](custom-fields.md) per als tipus admesos, exemples d'esquemes, validació, privadesa, ordre de camp i proves.

## Inclou secrets d'un altre fitxer

`config.inc.php` pot incloure un altre fitxer, però el camí ha de ser absolut:

```php
require '/etc/mrbs/database-secrets.php';
```

El fitxer inclòs hauria de retornar o assignar només els valors esperats i ser llegible pel temps d'execució de PHP. Manteniu-lo fora de l'arrel web.

Les variables d'entorn també es poden llegir de manera explícita:

```php
$db_password = getenv('MRBS_DB_PASSWORD');
```

Valideu que existeix un valor obligatori en lloc d'acceptar silenciosament un secret buit.

## Multilloc

Multisite utilitza una configuració global més una configuració específica del lloc a sota `sites/<site>/`. Com a mínim, cada lloc necessita un prefix de taula aïllat:

```php
$multisite = true;
$db_tbl_prefix = 'berlin_';
```

L'autenticació, el correu, el tema i altres configuracions poden variar segons el lloc. Vegeu [Multilloc](../operations/multisite.md).

## Depuració

Habiliteu el comportament de depuració només temporalment i no l'exposeu mai a usuaris no fiables. La sortida de depuració específica de la integració pot contenir dades de directoris, capçaleres, detalls del servidor de correu o informació personal.

Mantenir el registre de credencials desactivat:

```php
$auth['log_credentials'] = false;
```

## Manteniment segur d'actualització

Per a cada actualització de MRBS:

1. Feu una còpia de seguretat de la configuració activa.
2. Comenceu des de la nova versió `config.inc.php-sample`.
3. Compareu les substitucions antigues amb les noves predeterminades.
4. Transfereix només la configuració intencionada.
5. Elimineu les variables obsoletes informades per les comprovacions de compatibilitat.
6. Executeu la validació de la sintaxi i les proves funcionals.

Eviteu copiar els antics valors predeterminats complets a la nova configuració; que amaga nous valors predeterminats i dificulta les actualitzacions posteriors.

## Llista de verificació de validació

```console
php -l /var/www/mrbs/config.inc.php
```

A continuació, comproveu:

- versions de l'aplicació i de la base de dades activades **Ajuda**;
- connexió a la base de dades i prefix de taula;
- fus horari de l'habitació i comportament d'estiu;
- inici de sessió, tancament de sessió, caducitat i mapes d'administrador;
- opinions públiques i privades;
- crear, editar, suprimir, repetir i límits de polítiques;
- remitent de correu electrònic, destinataris i TLS;
- informes, exportacions, quiosc i llocs múltiples on s'utilitzen; i
- registres sense contrasenyes ni dades privades.

## Disseny de fitxer recomanat

Manteniu el fitxer breu i agrupat:

```php
<?php
declare(strict_types=1);
namespace MRBS;

// Timezone
$timezone = 'Europe/Berlin';

// Database
$dbsys = 'mysql';
// ...

// Authentication
$auth['type'] = 'db';
$auth['session'] = 'php';

// Site-specific overrides
// ...
```

Cada anul·lació no òbvia hauria d'explicar per què la instal·lació ho necessita.
