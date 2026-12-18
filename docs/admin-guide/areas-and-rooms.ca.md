# Àrees i aules

Les àrees i les aules són el nucli d'una instal·lació d'MRBS.

## Planificació de la jerarquia

Utilitzeu una àrea per agrupar els recursos que comparteixin la mateixa configuració de reserva. Una àrea pot correspondre, per exemple, a:

- un edifici o campus;
- una zona horària;
- un departament amb els seus propis administradors;
- un horari o una resolució temporal; o
- una política comuna de reserves i privadesa.

Utilitzeu aules per representar cadascun dels recursos que es poden reservar.

## Configuració de l'àrea

L'administració de l'àrea controla la configuració com ara:

- fus horari;
- programació per temps o per períodes;
- horaris d'obertura i tancament;
- resolució de franges horàries i durada predeterminada;
- finestres de reserva anticipada i cancel·lació;
- durada màxima de la reserva i límits d'ús;
- privadesa;
- aprovació, recordatoris i confirmació;
- registre; i
- tipus de reserva predeterminat.

La configuració desada per a una àrea existent s'emmagatzema a la base de dades.

!!! important

    `areadefaults.inc.php` proporciona els valors predeterminats de les àrees **noves**. Modificar-lo no actualitza les àrees existents. Editeu aquestes àrees mitjançant **Aules**.

## Configuració de l'aula

Assigneu a cada aula un nom únic i fàcil de reconèixer. Les descripcions poden incloure dades sobre la capacitat, l'equipament, l'accessibilitat o la ubicació.

Els camps de contacte de l'administrador es poden utilitzar per enviar notificacions i delegar la gestió. Mantingueu les adreces actualitzades, especialment si els administradors d'àrea o d'aula reben missatges sobre les reserves.

## Mode període

El mode de períodes substitueix les hores per franges amb nom, com ara classes o torns. Definiu els períodes a la configuració abans de crear o modificar una àrea que els utilitzi.

Els canvis en un horari que ja s'utilitza poden afectar la visualització de les reserves existents. Planifiqueu i proveu qualsevol canvi important dels períodes abans d'aplicar-lo a producció.

## Camps personalitzats de l'aula

MRBS pot mostrar a les aules columnes addicionals de la base de dades. Els camps personalitzats requereixen una modificació de l'esquema i la configuració de les etiquetes o les opcions de selecció.

Feu primer una còpia de seguretat de la base de dades i seguiu les regles dels camps personalitzats descrites al document [`INSTALL.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/INSTALL.md) original d'MRBS 1.13.3.
