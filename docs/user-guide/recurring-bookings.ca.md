# Reserves recurrents

Les reserves recurrents creen una sèrie a partir d'un formulari de reserva. Són útils per a reunions setmanals d'equip, revisions mensuals, períodes de docència i altres esdeveniments habituals.

## Creació d'una sèrie

Quan la recurrència està disponible:

1. Creeu una reserva amb normalitat.
2. Activeu l'opció de repetició.
3. Trieu el patró i l'interval de recurrència.
4. Establiu la data de finalització de la sèrie.
5. Reviseu les dates generades i deseu la reserva.

Els patrons exactes que s'ofereixen depenen del mode de calendari configurat.

## Posicions mensuals

MRBS distingeix entre un dia feiner numerat i l'últim dia feiner d'un mes.

- **Cinquè dilluns** crea una ocurrència només en mesos que contenen cinc dilluns.
- **Últim dilluns** utilitza el quart dilluns quan un mes només en té quatre.

La mateixa distinció s'aplica quan es fa el recompte des de final de mes.

## Conflictes i límits

Es comprova cada ocurrència generada. Una sèrie pot fallar quan:

- una o més dates entren en conflicte amb una reserva existent;
- un esdeveniment infringeix una política d'àrea;
- la sèrie supera el nombre màxim d'entrades configurat; o
- la data de finalització sol·licitada està fora de la finestra de reserva permesa.

MRBS 1.12.2 admet per defecte un màxim de 366 entrades generades. Els administradors poden canviar `$max_rep_entrys`, però convé mantenir un límit raonable per evitar que es creïn accidentalment sèries massa grans.

## Canviar o suprimir una sèrie

En editar o suprimir una reserva repetida, MRBS distingeix entre una única ocurrència i la sèrie.

Utilitzeu un canvi d'una sola ocurrència per a una excepció, com ara una reunió moguda. Canvieu la sèrie quan l'horari mateix hagi canviat.

!!! warning

    Abans de suprimir o canviar substancialment una sèrie de llarga durada, comproveu si ja s'han modificat les ocurrències individuals. Una acció de tota la sèrie pot afectar més reserves del previst.
