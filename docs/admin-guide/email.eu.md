# Posta elektroniko bidezko jakinarazpenak

MRBSk administratzaileei, geletako kontaktuei, erreserben sortzaileei eta beste hartzaile batzuei jakinaraz diezaieke erreserbak aldatzen direnean.

## Aukeratu bidalketa-metodoa

MRBS 1.14.2 bertsioak PHP mail, Sendmail, qmail eta SMTP bidalketa-metodoak onartzen ditu. SMTP izan ohi da diagnostikatzeko eta babesteko aukerarik errazena.

```php
$mail_settings['admin_backend'] = 'smtp';

$smtp_settings['host'] = 'mail.example.org';
$smtp_settings['port'] = 587;
$smtp_settings['auth'] = true;
$smtp_settings['secure'] = 'tls';
$smtp_settings['username'] = 'mrbs@example.org';
$smtp_settings['password'] = 'replace-this-password';
```

Autentifikazioa erabiltzen duen SMTP konexioak TLS behar du lehenespenez. `$smtp_settings['secure']` hutsik badago, STARTTLS erabiltzen da.

Ez argitaratu posta-kredentzialak.

## Konfiguratu igorlea eta hartzaileak

Ezarri baliozko igorle-helbide bat eta erabaki zein rol jasotzen dituzten mezuak:

```php
$mail_settings['from'] = 'mrbs@example.org';
$mail_settings['recipients'] = 'facilities@example.org';

$mail_settings['admin_on_bookings'] = true;
$mail_settings['area_admin_on_bookings'] = true;
$mail_settings['room_admin_on_bookings'] = true;
$mail_settings['booker'] = true;
```

Erreserba berriei, aldatuei eta ezabatuei buruzko mezuak bereizita gaitu ditzakezu.

Xehetasunak posta elektronikoz bidali aurretik, MRBSk jatorrizko erreserba editatzeko baimena egiaztatzen du. Aldaketa deseginez gero, zain dauden jakinarazpenak baztertzen ditu.

## Mezuaren edukia

Mezuek honako hauek izan ditzakete:

- erreserbaren xehetasunak;
- HTML formatua; eta
- iCalendar eranskin bat.

Kontuan hartu pribatutasuna xehetasun guztiak sartu aurretik. Posta elektronikoa aplikazioaren sarbide-kontrolaren mugatik kanpo irteten da.

## Garraioaren segurtasuna

Mantendu parekoaren eta ostalari-izenaren egiaztapena gaituta SMTP TLS erabiltzean:

```php
$smtp_settings['ssl_verify_peer'] = true;
$smtp_settings['ssl_verify_peer_name'] = true;
$smtp_settings['ssl_allow_self_signed'] = false;
```

Instalatu ziurtagiri-autoritate egokia egiaztapena desgaitu beharrean.

## Proben jakinarazpenak

Sortu, aldatu eta ezabatu proba-erreserba bat. Egiaztatu:

- igorle eta erantzuteko helbideak;
- aurreikusitako To eta Cc hartzaileak;
- eremu- eta gela-administratzaileei bidaltzea;
- HTML eta testu arrunten errendatzea;
- iCalendar eranskinaren portaera; eta
- posta-zerbitzariak mezu bat iristen ez denean erregistratzen du.

Gaitu `$mail_settings['debug']` aldi baterako soilik eta ziurtatu arazketa-irteerak ezin dituela kredentzialak erakutsi erabiltzaileei.

[Pasahitza berrezarri](../authentication/database.md) · `$url_base`
