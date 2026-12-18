# Recerca i informes

La cerca ajuda els usuaris a trobar reserves. Els informes proporcionen resultats estructurats per a un interval de dates i es poden exportar.

## Cerca

Utilitzeu la cerca quan coneixeu part del títol, la descripció, el creador o un altre camp indexat d'una reserva. Els resultats estan paginats; la mida de la pàgina predeterminada està controlada per `$search["count"]`.

Els camps privats i els detalls de la reserva romanen subjectes al control d'accés.

## Informes

Els informes es poden filtrar per:

- interval de dates;
- àrea o aula;
- tipus de reserva;
- creador;
- descripció o altres camps de reserva; i
- camps personalitzats afegits a la base de dades.

El període d'informe predeterminat és de 60 dies a MRBS 1.13.3.

## Exportació

Segons l'informe i la configuració de la instal·lació, els resultats es poden baixar com a CSV, full de càlcul o altres formats compatibles.

Les entrades del calendari també es poden exportar com a dades d'iCalendar. Això està pensat per a l'intercanvi amb clients de calendari i altres sistemes de programació.

En exportar a CSV, s’afegeix un apòstrof davant dels textos que comencen per `=`, `+`, `-`, `@`, `TAB`, `CR`. Els números no canvien.

```text
@team  →  '@team
-12    →  -12
```

## Informes públics

Els administradors poden exposar els informes seleccionats sense una autenticació normal mitjançant les claus d'informes i les llistes de permís. Això està desactivat per defecte.

!!! warning

    L'accés als informes públics pot revelar informació de les reserves. Restringiu les àrees i les aules permeses, utilitzeu claus difícils d'endevinar i verifiqueu el resultat sense iniciar sessió abans de publicar un enllaç.
