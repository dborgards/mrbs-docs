# Hasierako konfigurazioa

Osatu urrats hauek MRBS erabiltzaile arruntei zabaldu aurretik.

## Sortu lehen administratzailea

Autentifikazio-metodo lehenetsia `db` da. Instalazio berri batean, MRBSk lehen administratzaile-kontua sortzeko eskatuko dizu.

Erabili pasahitz sendoa duen administratzaile-kontu esklusibo bat. Sortu administratzaileak ez diren kontu bereiziak ohiko erreserbetarako, administratzaile-kontua eguneroko lanerako erabili beharrean.

Beste autentifikazio-metodo bat hautatu baduzu, zehaztu administratzaileen mapaketa jarraitu aurretik. Ikusi [Autentifikazioa](../authentication/index.md).

## Sortu baliabide mota bat

**Baliabide mota** batek kokapena, ordutegia edo erreserba-politika partekatzen duten baliabideak biltzen ditu. Eraikin bat, bulego bat, campus bat edo ekipamendu-multzo bat izan daiteke.

1. Hasi saioa administratzaile gisa.
2. Ireki **Baliabideak**.
3. Gehitu baliabide mota bat.
4. Ezarri ordu-zona, ordutegia, denbora-tartearen bereizmena eta erreserba-politika.
5. Gorde baliabide mota.

Datu-basean gordetako baliabide motaren ezarpenak baliabide mota horri aplikatzen zaizkio. `areadefaults.inc.php` edo baliokideen gainidatzeek geroago sortutako baliabide motei bakarrik eragiten diete.

## Sortu baliabide bat

Erreserba daitekeen elementu bakoitza baliabide gisa irudikatzen da.

1. Ireki baliabide mota **Baliabideak** atalean.
2. Gehitu baliabide bat.
3. Eman izena eta deskribapen argia.
4. Gehitu harremanetarako xehetasunak edo administratzailearen helbidea beharrezkoa bada.
5. Gorde baliabidea.

Baliabideek bilera-areto fisikoak baino gehiago irudika ditzakete; adibidez, ibilgailuak, ekipoak, mahaiak edo irakaskuntza-espazioak.

## Egin proba erreserba

Ireki egutegi-ikuspegia, aukeratu erabilgarri dagoen ordu-tarte bat eta sortu proba-erreserba labur bat. Egiaztatu honako hau:

- erreserba espero den baliabidean eta ordu-eremuan agertzen da;
- gainjarritako beste erreserba bat baztertzen da;
- sortzaileak erreserba editatu edo ezabatu dezake;
- administratzaile batek kudea dezake; eta
- konfiguratutako posta elektronikoko hartzaileek mezu bat jasotzen dute.

Ezabatu probako erreserba egiaztapena amaitzen denean.

## Berrikusi instalazioa

Administratzaile gisa, ireki **Laguntza** eta berretsi:

- MRBS 1.12.2 bertsioaren berri ematen du;
- espero den datu-base sistema konektatuta dago;
- nahi diren autentifikazio- eta saio-metodoak aktibo daude;
- zerbitzariaren ordua eta baliabidearen ordu-zona zuzenak dira; eta
- beharrezko PHP luzapenak kargatzen dira.

Ondoren, berrikusi:

- [Segurtasuna](../operations/security.md)
- [Erabiltzaileak eta baimenak](../admin-guide/users-and-permissions.md)
- [Erreserba-politikak](../admin-guide/booking-policies.md)
- [Posta elektroniko bidezko jakinarazpenak](../admin-guide/email.md)
