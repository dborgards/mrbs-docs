# Resolució de problemes

Comenceu amb el símptoma i, a continuació, verifiqueu la capa rellevant sense exposar les credencials.

## Pàgina en blanc o error del servidor

1. Comproveu els registres d'errors del servidor web i PHP.
2. Confirmeu que la versió de PHP compleix els requisits.
3. Comproveu la sintaxi de PHP:

   ```console
   php -l config.inc.php
   ```

4. Verifiqueu els permisos dels fitxers i la ruta d'inclusió de PHP.
5. Confirmeu que s'han carregat les extensions necessàries.

## La connexió a la base de dades falla

Comproveu `$dbsys`, host, port, nom de base de dades, nom d'usuari, contrasenya i prefix de taula. Confirmeu que el controlador PDO coincident estigui instal·lat i proveu l'accés a la xarxa o al sòcol des de l'amfitrió de l'aplicació.

No publiqueu les credencials de producció en una incidència.

## L'inici de sessió falla

Determineu si l'error es troba en la gestió de sessions o en la verificació de credencials. A continuació, comproveu:

- els valors configurats de `$auth["session"]` i `$auth["type"]`;
- disponibilitat del proveïdor d'identitat i TLS;
- filtres d'usuari, rols, grups o atributs;
- comptes inhabilitats o caducats; i
- les extensions PHP que requereix el sistema d'autenticació.

Mantingueu un procediment de recuperació independent per a l'accés de l'administrador.

### [Sessions amb galetes](../admin-guide/config-file.md#session-cookie)

Ara s’aplica `$auth['session_cookie']['include_ip']`. Amb el valor predeterminat (`true`), canviar d’adreça IP obliga a tornar a iniciar sessió. Feu servir `false` només si els canvis freqüents dificulten l’accés.

### [Restableix la contrasenya](../authentication/database.md)

Amb `db`, restablir la contrasenya requereix l’URL públic complet a `$url_base`, amb protocol, servidor i camí. Si falta, s’amaga l’enllaç i les sol·licituds tornen a l’inici de sessió.

```php
$url_base = "https://example.org/mrbs";
```

## Importar un calendari per URL

Feu servir l’URL HTTP o HTTPS final. El nom de l’amfitrió s’ha de resoldre només en adreces IP públiques i el servidor web s’hi ha de poder connectar directament. MRBS no segueix redireccions.

Si el calendari és en una intranet o en una adreça privada, baixeu-lo i importeu-lo com a fitxer.

## Els temps estan equivocats

Verifiqueu la zona horària de l'aula, el valor global `$timezone`, la zona horària de PHP i els canvis d'horari d'estiu. Utilitzeu la zona horària de les aules, que no ha de coincidir necessàriament amb la del servidor o la de l'administrador.

## El correu electrònic no arriba

Verifiqueu l'esdeveniment activat i el tipus de destinatari i, a continuació, comproveu l'adreça del remitent, el sistema d'enviament, el transport SMTP, l'autenticació, TLS i els registres del servidor de correu. Proveu per separat la creació, la modificació i la supressió.

## Un canvi de configuració no té cap efecte

Les causes habituals inclouen:

- editar un fitxer per defecte en lloc de `config.inc.php`;
- canviar els valors per defecte de l'àrea quan l'àrea existent té paràmetres de base de dades;
- editar un desplegament o lloc diferent en mode multilloc;
- memòria cau d'opcode de PHP; i
- una assignació de configuració posterior que anul·la l'anterior.

## Recopilació d'informació de diagnòstic

Anoteu la versió d'MRBS, la versió de PHP, el tipus de base de dades, les extensions pertinents, el missatge d'error exacte, la pàgina afectada i els passos mínims per reproduir el problema. Oculteu les credencials, els identificadors de sessió, les adreces electròniques i les dades privades de les reserves.
