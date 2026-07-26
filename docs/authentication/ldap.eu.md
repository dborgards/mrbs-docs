# LDAP autentifikazioa

LDAP autentifikazioak MRBS erabiltzaileak OpenLDAP edo Microsoft Active Directory bezalako LDAP direktorio baten aurka egiaztatzen ditu.

```php
$auth["type"] = "ldap";
$auth["session"] = "php";
```

PHP LDAP luzapena instalatu behar da.

## Konexio-ezarpenak

Konfiguratu direktorio-zerbitzariak, protokoloaren bertsioa, garraio-segurtasuna, oinarrizko izen bereizgarria eta bilaketa-iragazkiak `config.inc.php`-n. Kopiatu dagokion LDAP ezarpenak `systemdefaults.inc.php`-tik aldatu aurretik.

Nahiago enkriptatutako garraioa:

- LDAPS onartzen den tokian; edo
- LDAP StartTLS-rekin.

Instalatu eta egiaztatu direktorioa zerbitzariaren ziurtagiri-katea. Ez desgaitu egiaztapena ziurtagiriaren arazo bati aurre egiteko.

## Erabiltzaileen bilaketa

Saioa hasteko izena konfiguratutako erabiltzailearen atributu eta iragazkia erabiliz kokatzen da. Direktorio-diseinuak desberdinak dira, beraz, proba honekin:

- erabiltzaile arrunta;
- administratzaile bat;
- baimendutako erakunde-unitatetik kanpoko erabiltzaile bat;
- desgaitutako kontu bat; eta
- ASCII ez diren karaktere baliozkoak dituen erabiltzaile-izena, hala badagokio.

## Taldeak eta administratzaileak

MRBS direktorio-atributuak eta talde-kidetasuna erabil ditzake erabiltzaileak identifikatzeko edo deskribatzeko. Ziurtatu habiaraturiko taldeen portaera zure direktorio eta dokumentuarekin bat datorrela MRBS administrazioa duten taldeek.

## Atributuen mapak

Aukerako mapak helbide elektronikoak eta bistaratzeko izenak lor ditzakete:

```php
$ldap_get_user_email = true;
$ldap_email_attrib = 'mail';
$ldap_name_attrib = 'cn';
```

Atributuen izenak eta itzultzen diren formatuak aldatzen dira LDAP inplementazioen artean.

## Arazoak modu seguruan konpontzea

LDAP arazketa-aukerek direktorioaren xehetasunak azal ditzakete. Gaitu proba mugatu baterako soilik, mugatu irteerarako sarbidea eta desgaitu berehala.

Saioak huts egiten duenean, egiaztatu garraioa eta ziurtagiriak bilaketa-iragazkiak edo kredentzialak aldatu aurretik.