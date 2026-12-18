# Bilaketa eta txostenak

Bilaketak erabiltzaileei erreserbak aurkitzen laguntzen die. Txostenek data-tarte baterako emaitza egituratuak eskaintzen dituzte eta esporta daitezke.

## Bilatu

Erabili bilaketa erreserbaren izenburuaren edo deskribapenaren zati bat, sortzailearen izena edo indexatutako beste eremu baten balioa ezagutzen duzunean. Emaitzak orrialdeka banatzen dira; orrialde bakoitzeko emaitza-kopuru lehenetsia `$search["count"]`-k zehazten du.

Eremu pribatuak eta erreserbaren xehetasunak sarbide-kontrolaren menpe geratzen dira.

## Txostenak

Txostenak honela iragazi daitezke:

- data tartea;
- eremua edo gela;
- erreserba mota;
- sortzailea;
- deskribapena edo beste erreserba eremuak; eta
- datu-baseari gehitutako eremu pertsonalizatuak.

MRBS 1.13.3 bertsioan, txostenaren aldi lehenetsia 60 egunekoa da.

## Esportatu

Txostenaren eta instalazioaren konfigurazioaren arabera, emaitzak CSV, kalkulu-orri edo onartzen diren beste formatu batzuetan deskarga daitezke.

Egutegiko sarrerak iCalendar datu gisa ere esporta daitezke. Formatu hori egutegi-aplikazioekin eta beste antolaketa-sistema batzuekin datuak trukatzeko da.

CSV esportazioak apostrofoa gehitzen die `=`, `+`, `-`, `@`, `TAB`, `CR` karaktereekin hasten diren testuei. Zenbakiak ez dira aldatzen.

```text
@team  →  '@team
-12    →  -12
```

## Txosten publikoak

Administratzaileek hautatutako txostenak ohiko autentifikaziorik gabe argitara ditzakete, txosten-gakoak eta baimen-zerrendak erabiliz. Aukera hori lehenespenez desgaituta dago.

!!! warning

    Txosten publiko baterako sarbideak erreserben informazioa agerian utz dezake. Mugatu baimendutako eremuak eta gelak, erabili asmatzen zailak diren gakoak eta, esteka argitaratu aurretik, egiaztatu emaitza saioa hasi gabe.
