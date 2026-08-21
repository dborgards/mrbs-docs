# Prva postavitev

Preden MRBS omogočite običajnim uporabnikom, izvedite naslednje korake.

## Ustvarite prvega skrbnika

Privzeti način preverjanja pristnosti je `db`. Pri novi namestitvi MRBS od vas zahteva, da ustvarite prvi skrbniški račun.

Uporabite edinstven račun z močnim geslom. Ustvarite ločene neskrbniške račune za običajne rezervacije namesto uporabe skrbniškega računa za vsakodnevno delo.

Če ste izbrali drug način preverjanja pristnosti, pred nadaljevanjem določite preslikavo skrbnikov. Glej [Preverjanje pristnosti](../authentication/index.md).

## Ustvarite področje

**Področje** združuje prostore, ki imajo skupno lokacijo, urnik ali politiko rezervacij. Primeri vključujejo zgradbo, pisarno, kampus ali zbirko opreme.

1. Prijavite se kot skrbnik.
2. Odprite **Prostori**.
3. Dodajte področje.
4. Nastavite njegov časovni pas, delovni čas, časovno ločljivost in politiko rezervacij.
5. Shranite področje.

Nastavitve področja, shranjene v bazi podatkov, veljajo za to področje. Spremembe `areadefaults.inc.php` ali enakovrednih preglasitev vplivajo samo na pozneje ustvarjena področja.

## Ustvarite prostor

Vsak vir, ki ga je mogoče rezervirati, je predstavljen kot prostor.

1. Odprite področje v razdelku **Prostori**.
2. Dodajte prostor.
3. Dajte mu jasno ime in opis.
4. Po potrebi dodajte kontaktne podatke ali naslov skrbnika.
5. Shranite prostor.

Prostori lahko predstavljajo več kot fizične sejne sobe – na primer vozila, opremo, mize ali prostore za poučevanje.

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
