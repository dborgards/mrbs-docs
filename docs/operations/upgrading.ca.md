# Actualització

Planifiqueu una actualització de MRBS com a canvi d'aplicació i base de dades.

## Abans de l'actualització

1. Llegiu les notes de la versió de cada versió que es creua.
2. Feu una còpia de seguretat de la base de dades i comproveu que es pugui restaurar.
3. Fes una còpia de seguretat `config.inc.php`, temes personalitzats, fitxers de preguntes freqüents del lloc i altres canvis locals.
4. Enregistreu la configuració actual de PHP, base de dades, autenticació i correu.
5. Programar una finestra de manteniment per als sistemes de producció.

!!! warning

    No sobreescriu la instal·lació i suposa que els canvis locals perduraran. Compareu la vostra configuració amb la nova mostra i torneu a aplicar substitucions intencionades.

## Substituïu els fitxers de l'aplicació

Instal·leu una còpia neta de la nova versió. Transferiu fitxers específics del lloc, no fitxers d'aplicacions antigues.

En particular:

- començar des del nou `config.inc.php-sample`;
- transferir els valors necessaris de l'antic `config.inc.php`;
- tornar a aplicar temes personalitzats i contingut de preguntes freqüents deliberadament; i
- no substituïu els nous fitxers predeterminats per còpies antigues.

## Actualització de la base de dades

Les actualitzacions d'MRBS admeten esquemes històrics automàticament quan s'executa l'aplicació per primera vegada. Pot sol·licitar credencials de base de dades amb drets per alterar taules.

Utilitzeu un compte d'actualització dedicat si el compte d'execució normal no pot canviar l'esquema.

## Verificació

Després de l'actualització, prova:

- iniciar sessió i tancar sessió;
- accés d'administrador;
- visualitzacions diàries, setmanals i mensuals;
- crear, editar i suprimir;
- reserves recurrents;
- aprovació i registre quan estigui habilitat;
- cerca, informes i exportació;
- lliurament de correu electrònic; i
- camins de fons o d'integració com ara l'inici de sessió LDAP, SAML o CMS.

Comproveu l'administrador **Ajuda** pàgina per a les versions esperades de MRBS i d'esquema.

## Retrocés

Una recuperació requereix tant els fitxers d'aplicació anteriors com una còpia de seguretat de la base de dades compatible. La restauració només dels fitxers pot deixar l'aplicació antiga connectada a un esquema més nou.