# Actualització

Planifiqueu una actualització de MRBS com a canvi d'aplicació i base de dades.

## Abans de l'actualització

1. Llegiu les notes de totes les versions incloses en el salt d'actualització.
2. Feu una còpia de seguretat de la base de dades i comproveu que es pugui restaurar.
3. Feu una còpia de seguretat de `config.inc.php`, dels temes personalitzats, dels fitxers de preguntes freqüents del lloc i de qualsevol altre canvi local.
4. Anoteu la configuració actual de PHP, de la base de dades, de l'autenticació i del correu.
5. Programeu una finestra de manteniment per als sistemes de producció.

!!! warning

    No sobreescriviu la instal·lació suposant que els canvis locals es conservaran. Compareu la configuració amb el nou fitxer de mostra i torneu a aplicar intencionadament les personalitzacions necessàries.

## Substituïu els fitxers de l'aplicació

Instal·leu una còpia neta de la nova versió. Transferiu fitxers específics del lloc, no fitxers d'aplicacions antigues.

En particular:

- comenceu amb el nou `config.inc.php-sample`;
- transferiu-hi els valors necessaris de l'antic `config.inc.php`;
- torneu a aplicar de manera expressa els temes personalitzats i el contingut de les preguntes freqüents; i
- no substituïu els nous fitxers predeterminats per còpies antigues.

## Actualització de la base de dades

Les actualitzacions d'MRBS adapten automàticament els esquemes antics quan l'aplicació nova s'executa per primera vegada. El procés pot demanar credencials de base de dades amb permisos per modificar taules.

Utilitzeu un compte d'actualització dedicat si el compte d'execució normal no pot canviar l'esquema.

## Verificació

Després de l'actualització, proveu:

- iniciar sessió i tancar sessió;
- accés d'administrador;
- visualitzacions diàries, setmanals i mensuals;
- crear, editar i suprimir;
- reserves recurrents;
- aprovació i registre quan estigui habilitat;
- cerca, informes i exportació;
- lliurament de correu electrònic; i
- sistemes d'autenticació o integració com ara LDAP, SAML o un CMS.

Comproveu a la pàgina **Ajuda** de l'administrador que les versions d'MRBS i de l'esquema siguin les esperades.

## Retrocés

Una recuperació requereix tant els fitxers d'aplicació anteriors com una còpia de seguretat de la base de dades compatible. La restauració només dels fitxers pot deixar l'aplicació antiga connectada a un esquema més nou.
