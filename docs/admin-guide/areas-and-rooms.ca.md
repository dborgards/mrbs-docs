# Zones i habitacions

Les àrees i habitacions són el nucli d'una instal·lació MRBS.

## Planificar la jerarquia

Utilitzeu una àrea per als recursos que comparteixen el comportament de la programació. Els bons límits de la zona inclouen:

- un edifici o campus;
- una zona horària;
- un departament amb els seus propis administradors;
- un horari o resolució de temps; o
- una política comuna de reserves i privadesa.

Utilitzeu sales per als recursos individuals que la gent reserva.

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

    `areadefaults.inc.php` proporciona valors predeterminats per a **nou** àrees. En canviar-lo, no s'actualitzen les àrees existents. Editeu les àrees existents mitjançant **Habitacions**.

## Configuració de l'habitació

Dóna a cada habitació un nom únic i reconeixible. Les descripcions poden incloure instruccions de capacitat, equipament, accessibilitat o ubicació.

Els camps de contacte de l'administrador es poden utilitzar per a notificacions i gestió delegada. Manteniu les adreces actualitzades, especialment quan els administradors d'àrea o de sala reben missatges de reserva.

## Mode període

El mode de període substitueix les hores del rellotge per espais amb nom, com ara lliçons o torns. Definiu els períodes en configuració abans de crear o canviar una àrea que els utilitzi.

Els canvis en un horari en directe poden afectar com es mostren les reserves existents. Planificar i provar els canvis significatius del període abans d'aplicar-los a la producció.

## Camps de sala personalitzats

MRBS pot mostrar columnes de bases de dades addicionals a les sales. Els camps personalitzats requereixen un canvi d'esquema i una configuració per a les etiquetes o opcions de selecció.

Feu una còpia de seguretat de la base de dades primer i seguiu les regles de camps personalitzats de l'original `INSTALL` document per a MRBS 1.12.2.