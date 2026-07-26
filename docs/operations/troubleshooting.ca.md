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

No enganxeu les credencials de producció en un problema.

## L'inici de sessió falla

Determineu si l'error es troba en la gestió de sessions o en la verificació de credencials. A continuació, comproveu:

- el configurat `$auth["session"]` i `$auth["type"]`;
- disponibilitat del proveïdor d'identitat i TLS;
- filtres d'usuari, rols, grups o atributs;
- comptes inhabilitats o caducats; i
- Extensions PHP requerides pel backend.

Mantingueu un procediment de recuperació independent per a l'accés de l'administrador.

## Els temps estan equivocats

Verifiqueu la zona horària de la sala, la zona horària, global `$timezone`, la zona horària PHP i la transició a l'estiu. Utilitzeu la zona horària de les sales, no necessàriament el servidor o l'administrador.

## El correu electrònic no arriba

Verifiqueu l'esdeveniment activat i la funció del destinatari i, a continuació, comproveu l'adreça del remitent, el backend, el transport SMTP, l'autenticació, el TLS i els registres del servidor de correu. Proveu de crear, canviar i suprimir per separat.

## Un canvi de configuració no té cap efecte

Les causes habituals inclouen:

- editar un fitxer per defecte en lloc de `config.inc.php`;
- canviar els valors per defecte de l'àrea quan l'àrea existent té paràmetres de base de dades;
- editar un desplegament o lloc diferent en mode multilloc;
- Emmagatzematge en memòria cau del codi operatiu PHP; i
- una assignació de configuració posterior que anul·la l'anterior.

## Recull diagnòstics útils

Enregistreu la versió MRBS, la versió PHP, el tipus de base de dades, la llista d'extensions rellevant, l'error exacte, la pàgina afectada i la reproducció mínima. Redacta credencials, identificadors de sessió, adreces de correu electrònic i dades de reserva privades.