# Lehenengo konfigurazioa

Osatu urrats hauek MRBS erabiltzaile arruntei ireki aurretik.

## Sortu lehen administratzailea

Autentifikazio metodo lehenetsia `db` da. Instalazio berri batean MRBS lehen administratzaile-kontua sortzeko eskatzen dizu.

Erabili pasahitz sendoa duen kontu esklusibo bat. Sortu administratzaileak ez diren kontu bereiziak erreserba arruntetarako administratzaile kontua eguneroko lanerako erabili beharrean.

Beste autentifikazio backend bat hautatu baduzu, definitu bere administratzailearen mapaketa jarraitu aurretik. Ikusi [Autentifikazioa](../authentication/index.md).

## Sortu eremu bat

**baliabide mota** talde batek kokapena, ordutegia edo erreserba-politika partekatzen duten gelak biltzen ditu. Adibideak eraikina, bulegoa, campusa edo ekipamendu-bilduma dira.

1. Hasi saioa administratzaile gisa.
2. Ireki **Baliabideak**.
3. Gehitu eremu bat.
4. Ezarri bere ordu-eremua, ordutegia, orduaren ebazpena eta erreserba-politika.
5. Gorde eremua.

Datu-basean gordetako eremu-ezarpenak eremu horri aplikatzen zaizkio. `areadefaults.inc.php` edo baliokideen gainidatzeek geroago sortutako eremuei bakarrik eragiten diete.

## Sortu baliabide bat

Erreserba daitekeen baliabide bakoitza gela gisa irudikatzen da.

1. Ireki eremua **Logelak**.
2. Gehitu gela bat.
3. Eman izena eta deskribapen argia.
4. Gehitu harremanetarako xehetasunak edo administratzailearen helbidea beharrezkoa bada.
5. Gorde gela.

Gelak bilera-areto fisikoak baino gehiago irudika ditzakete; adibidez, ibilgailuak, ekipoak, mahaiak edo irakaskuntza-espazioak.

## Egin proba erreserba

Ireki egutegi-ikuspegia, aukeratu erabilgarri dagoen ordu-tarte bat eta sortu proba-erreserba laburra. Egiaztatu hori:

- erreserba espero den gelan eta ordu-eremuan agertzen da;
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
- zerbitzariaren ordua eta gelako ordu-zona zuzenak dira; eta
- beharrezko PHP luzapenak kargatzen dira.

Ondoren, berrikusi:

- [Segurtasuna](../operations/security.md)
- [Erabiltzaileak eta baimenak](../admin-guide/users-and-permissions.md)
- [Erreserba politikak](../admin-guide/booking-policies.md)
- [Posta elektroniko bidezko jakinarazpenak](../admin-guide/email.md)