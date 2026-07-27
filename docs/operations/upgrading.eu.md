# Berritzea

Planifikatu MRBSren bertsio-berritzea aplikazioaren eta datu-basearen aldaketa gisa.

## Berritzea baino lehen

1. Irakurri tarteko bertsio bakoitzaren bertsio-oharrak.
2. Egin datu-basearen babeskopiak eta egiaztatu leheneratu daitekeela.
3. Egin babeskopiak `config.inc.php`, gai pertsonalizatuak, guneko FAQ fitxategiak eta tokiko beste aldaketa batzuk.
4. Dokumentatu uneko PHP, datu-base, autentifikazio eta posta-konfigurazioa.
5. Ekoizpen sistemen mantentze-leiho bat programatu.

!!! warning

    Ez gainidatzi instalazioa tokiko aldaketak berez mantenduko direla pentsatuz. Konparatu konfigurazioa adibide berriarekin, eta aplikatu berriro nahita egindako gainidazketak.

## Ordeztu aplikazioaren fitxategiak

Instalatu bertsio berriaren kopia garbi bat. Eraman guneko fitxategi espezifikoak, ez aplikazio zaharreko fitxategiak.

Bereziki:

- hasi `config.inc.php-sample` berritik;
- transferitu beharrezko balioak `config.inc.php` zaharretik;
- berriro aplikatu gai pertsonalizatuak eta FAQ edukia nahita; eta
- ez ordezkatu lehenetsitako fitxategi berriak kopia zaharrekin.

## Datu-basearen berritzea

MRBSk automatikoki eguneratzen ditu onartutako eskema zaharrak aplikazioa lehen aldiz exekutatzen denean. Datu-basearen kredentzialak eska ditzake taulak aldatzeko eskubideekin.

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
- autentifikazio- edo integrazio-bideak, hala nola LDAP, SAML edo CMS bidezko saio-hasiera.

Administratzaile gisa, egiaztatu **Laguntza** orrian MRBSren eta eskemaren espero diren bertsioak agertzen direla.

## Itzuli

Berreskuratzeak aurreko aplikazio-fitxategiak eta datu-base bateragarrien babeskopia behar ditu. Fitxategiak soilik leheneratzen badituzu, baliteke aplikazio zaharra eskema berriago batera konektatuta uztea.
