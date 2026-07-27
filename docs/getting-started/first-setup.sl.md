# Prva postavitev

Izvedite te korake, preden odprete MRBS običajnim uporabnikom.

## Ustvarite prvega skrbnika

Privzeti način preverjanja pristnosti je `db`. Pri novi namestitvi MRBS od vas zahteva, da ustvarite prvi skrbniški račun.

Uporabite edinstven račun z močnim geslom. Ustvarite ločene neskrbniške račune za običajne rezervacije namesto uporabe skrbniškega računa za vsakodnevno delo.

Če ste izbrali drugo zaledje za preverjanje pristnosti, pred nadaljevanjem definirajte njegovo skrbniško preslikavo. Glej [Preverjanje pristnosti](../authentication/index.md).

## Ustvarite območje

**območje** združuje sobe, ki imajo skupno lokacijo, urnik ali politiko rezervacij. Primeri vključujejo zgradbo, pisarno, kampus ali zbirko opreme.

1. Prijavite se kot skrbnik.
2. Odprite **Prostori**.
3. Dodajte območje.
4. Nastavite njegov časovni pas, delovni čas, časovno ločljivost in politiko rezervacij.
5. Shranite območje.

Nastavitve območja, shranjene v bazi podatkov, veljajo za to območje. Spremembe `areadefaults.inc.php` ali enakovrednih preglasitev vplivajo samo na pozneje ustvarjena področja.

## Ustvarite prostor

Vsak vir, ki ga je mogoče rezervirati, je predstavljen kot soba.

1. Odprite območje od **Sobe**.
2. Dodajte sobo.
3. Dajte mu jasno ime in opis.
4. Po potrebi dodajte kontaktne podatke ali naslov skrbnika.
5. Shranite prostor.

Sobe lahko predstavljajo več kot fizične sejne sobe – na primer vozila, opremo, mize ali prostore za poučevanje.

## Naredite poskusno rezervacijo

Odprite pogled koledarja, izberite razpoložljiv termin in ustvarite kratko testno rezervacijo. Preverite, da:

- rezervacija se prikaže v pričakovani sobi in časovnem pasu;
- druga prekrivajoča se rezervacija je zavrnjena;
- ustvarjalec lahko uredi ali izbriše rezervacijo;
- skrbnik ga lahko upravlja; in
- konfigurirani e-poštni prejemniki prejmejo sporočilo.

Izbrišite testno rezervacijo, ko je preverjanje končano.

## Preglejte namestitev

Kot skrbnik odprite **Help** in potrdite:

- MRBS poroča o različici 1.12.2;
- pričakovan sistem podatkovne baze je povezan;
- so predvidene metode avtentikacije in seje aktivne;
- čas strežnika in časovni pas sobe sta pravilna; in
- zahtevane razširitve PHP so naložene.

Nato preglejte:

- [Varnost](../operations/security.md)
- [Uporabniki in dovoljenja](../admin-guide/users-and-permissions.md)
- [Pravila rezervacije](../admin-guide/booking-policies.md)
- [E-poštna obvestila](../admin-guide/email.md)