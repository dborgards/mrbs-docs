# Notes de la versió MRBS 1.12.2

MRBS 1.12.2 es va publicar el 26 de maig de 2026. Aquest manual està escrit per a aquesta versió.

## Seguretat

El llançament inclou:

- prevenció de redireccions obertes;
- solucions per a possibles redireccions obertes en diversos camins;
- una correcció de redirecció oberta en mode quiosc, rastrejada com a CVE-2026-46688; i
- una correcció de falsificació de sol·licituds del costat del servidor relacionada amb la importació, rastrejada com a CVE-2026-46382.

## Compatibilitat i manteniment

Els canvis notables inclouen:

- correccions de compatibilitat amb PHP 8.5;
- millora de la detecció de controladors PDO que falten;
- recomanacions per a les extensions `intl` i `mbstring`;
- actualitzacions de PHPMailer;
- millores en el maneig de la localització i l'idioma; i
- dades actualitzades de l'URL de la zona horària.

## Millores funcionals

El llançament afegeix o millora:

- components iCalendar;
- importació i exportació de camps personalitzats;
- valors per defecte per als camps personalitzats d'entrada nova;
- ordenació d'usuaris sense distinció de majúscules i minúscules;
- gestió de la política de reserves per als administradors; i
- comportament del quiosc en instal·lacions multisite.

Per obtenir l'historial complet de canvis, llegiu el fitxer `NEWS` distribuït amb MRBS 1.12.2.

!!! note

    Les notes de la versió resumeixen els canvis; no substitueixen el [procediment d'actualització](../operations/upgrading.md) ni la revisió de la configuració local.
