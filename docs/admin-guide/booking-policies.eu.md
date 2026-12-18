# Erreserba-politikak

Erreserba-politika eremu bakoitzerako konfiguratzen da nagusiki. Erabili funtzionamendu-arauak ezartzeko, erabiltzaileek arauak gogoratuko dituztela espero beharrean.

## Denbora-mugak

Eremuak defini ditzakete:

- erreserba sortzeko gutxieneko eta gehieneko aurrerapena;
- erreserba ezabatzeko gutxieneko eta gehieneko aurrerapena;
- erreserbaren gehienezko iraupena;
- baimendutako erreserba-datarik aurreratuena eta azkena;
- baimendutako astegunak eta jaiegunak; eta
- erreserbak aldi-moduan irekitzen diren unea.

## Erabilera mugak

MRBSk erabiltzaile baten erreserba-kopurua edo guztira erreserbatutako denbora muga dezake eguneko, asteko, hileko, urteko edo etorkizuneko erreserba guztietarako.

Mugak eremuan eta esparru globalean daude. Erabiltzaileentzako sortutako politika dokumentatu, batez ere hainbat muga aldi berean aplikatzen direnean.

## Aldibereko erreserbak

Lehenespenez, gela batek ezin du gainjarritako erreserbarik izan. Politika gehigarriek erabiltzaile batek hainbat gela edo eremutan aldi bereko erreserbak izatea eragotz dezakete.

## Onarpena

Onarpena gaituta dagoenean, administratzaile arduradunek erreserbak berrikusten dituzte onartu aurretik. Konfiguratu jakinarazpen-hartzaileak eta egiaztatu zain dauden erreserbak pertsona egokientzat ikusgai daudela.

## Administratzailearen portaera

Administratzaileek politika batzuen salbuespena izan ohi dute. MRBS 1.13.3 bertsioak administratzaileek ere erreserba-politika bete behar izatea ezartzeko aukera du.

Erabili hau politikak erosotasun-arau bat baino funtzionamendu- edo segurtasun-murriztapen erreala adierazten duenean.

## Politiken salbuespenak

Erreserba mota espezifikoak hautatutako mugetatik salbuetsita egon daitezke. Mantendu salbuespenak estu eta dokumentatu zergatik dauden.

Erreserba mota aldatzean, formularioak gehieneko iraupena egiaztatzen du berriro. Zehaztu salbuespenak bereizita orduetarako eta aldietarako.

```php
$exempt_types['max_duration_secs'] = ['A'];
$exempt_types['max_duration_periods'] = ['B'];
```

## Probatu muga-kasuak

Arau garrantzitsu bakoitzeko, probatu:

- zehazki baimendutako mugan;
- mugatik kanpo;
- serie errepikakorra;
- egun anitzeko erreserba;
- erabiltzaile arrunta;
- administratzaile bat; eta
- eremuen artean mugitutako erreserba bat.
