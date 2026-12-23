# LDAP autentifikazioa

LDAP autentifikazioak MRBSko erabiltzaileak LDAP direktorio batean egiaztatzen ditu, hala nola OpenLDAP edo Microsoft Active Directory.

```php
$auth["type"] = "ldap";
$auth["session"] = "php";
```

PHP LDAP luzapena instalatu behar da.

## Konexio-ezarpenak

Konfiguratu direktorio-zerbitzariak, protokoloaren bertsioa, garraio-segurtasuna, oinarrizko izen bereizgarria eta bilaketa-iragazkiak `config.inc.php`-n. Kopiatu dagokion LDAP ezarpenak `systemdefaults.inc.php`-tik aldatu aurretik.

Pasahitz bidezko LDAP autentifikazioak LDAPS edo StartTLS behar du lehenespenez. StartTLS negoziazioak huts egiten badu, konexioa beti baztertzen da.

- LDAPS · `$ldap_host = 'ldaps://ldap.example.org';`
- StartTLS · `$ldap_host = 'ldap://ldap.example.org';` · `$ldap_tls = true;`

Instalatu eta egiaztatu direktorio-zerbitzariaren ziurtagiri-katea. Ez desgaitu egiaztapena ziurtagiri-arazo bati aurre egiteko.

## Erabiltzaileen bilaketa

Saioa hasteko izena konfiguratutako erabiltzaile-atributua eta iragazkia erabiliz bilatzen da. Direktorioen egiturak desberdinak dira; beraz, probatu hauekin:

- erabiltzaile arrunta;
- administratzaile bat;
- baimendutako erakunde-unitatetik kanpoko erabiltzaile bat;
- desgaitutako kontu bat; eta
- ASCII ez diren karaktere baliozkoak dituen erabiltzaile-izena, hala badagokio.

[`ldap_escape()`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/web/lib/MRBS/Auth/AuthLdap.php)
· `LDAP_ESCAPE_FILTER` / `LDAP_ESCAPE_DN`

## Taldeak eta administratzaileak

MRBSk direktorio-atributuak eta talde-kidetasuna erabil ditzake erabiltzaileak identifikatzeko edo deskribatzeko. Ziurtatu habiaratutako taldeen portaera zure direktorioarekin bat datorrela, eta dokumentatu zein taldek ematen duten MRBS administratzeko baimena.

## Atributuen mapak

Aukerako mapak helbide elektronikoak eta bistaratzeko izenak lor ditzakete:

```php
$ldap_get_user_email = true;
$ldap_email_attrib = 'mail';
$ldap_name_attrib = 'cn';
```

Atributuen izenak eta itzultzen diren formatuak aldatzen dira LDAP inplementazioen artean.

## Arazoak modu seguruan konpontzea

LDAP arazketa-aukerek direktorioaren xehetasunak agerian utz ditzakete. Gaitu proba mugatu baterako soilik, mugatu irteerarako sarbidea eta desgaitu berehala.

Konexioak huts egiten duenean, egiaztatu garraioa eta ziurtagiriak bilaketa-iragazkiak edo kredentzialak aldatu aurretik.
