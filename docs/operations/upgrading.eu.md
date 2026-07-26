# Berritzea

Planifikatu MRBS berritze bat aplikazio eta datu-base aldaketa gisa.

## Berritzea baino lehen

1. Irakurri gurutzatzen ari diren bertsio bakoitzaren bertsio-oharrak.
2. Egin datu-basearen babeskopiak eta egiaztatu leheneratu daitekeela.
3. Egin babeskopiak `config.inc.php`, gai pertsonalizatuak, guneko FAQ fitxategiak eta tokiko beste aldaketa batzuk.
4. Grabatu uneko PHP, datu-basea, autentifikazioa eta posta konfigurazioa.
5. Ekoizpen sistemen mantentze-leiho bat programatu.

!!! warning

    Ez gainidatzi instalazioa eta suposatu tokiko aldaketak iraungo dutela. Konparatu zure konfigurazioa lagin berriarekin eta aplikatu berriro nahitako baliogabetzeak.

## Ordeztu aplikazioaren fitxategiak

Instalatu bertsio berriaren kopia garbi bat. Eraman guneko fitxategi espezifikoak, ez aplikazio zaharreko fitxategiak.

Bereziki:

- hasi `config.inc.php-sample` berritik;
- transferitu beharrezko balioak `config.inc.php` zaharretik;
- berriro aplikatu gai pertsonalizatuak eta FAQ edukia nahita; eta
- ez ordezkatu lehenetsitako fitxategi berriak kopia zaharrekin.

## Datu-basearen berritzea

MRBS onartzen diren eskema historikoak automatikoki eguneratzen ditu aplikazioa lehen aldiz exekutatzen denean. Datu-basearen kredentzialak eska ditzake taulak aldatzeko eskubideekin.

Erabili eguneratze-kontu dedikatu bat exekuzio-denborako kontu arruntak eskema aldatu ezin badu.

## Egiaztapena

Berritu ondoren, probatu:

- saioa hasi eta amaitu;
- administratzaile sarbidea;
- egun, aste eta hilabete ikuspegiak;
- sortu, editatu eta ezabatu;
- erreserba errepikatuak;
- onarpena eta erregistroa gaituta dagoenean;
- bilaketa, txostenak eta esportazioa;
- posta elektronikoaren bidalketa; eta
- atzeko planoa edo integrazio bideak, hala nola LDAP, SAML edo CMS saioa hasteko.

Egiaztatu administratzailea **Laguntza** orrialdean espero diren MRBS eta eskema bertsioak ikusteko.

## Itzuli

Berreskuratzeak aurreko aplikazio-fitxategiak eta datu-base bateragarrien babeskopia behar ditu. Fitxategiak soilik leheneratzen badituzu, baliteke aplikazio zaharra eskema berriago batera konektatuta uztea.