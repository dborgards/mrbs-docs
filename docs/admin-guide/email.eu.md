# Posta elektroniko bidezko jakinarazpenak

MRBS administratzaileei, gelako kontaktuei, erreserba-sortzaileei eta beste hartzaileei jakinarazi diezaieke erreserbak aldatzen direnean.

## Aukeratu backend bat

MRBS 1.12.2 PHP posta, Sendmail, qmail eta SMTP backend-ak onartzen ditu. SMTP izan ohi da diagnostikatzeko eta ziurtatzeko aukerarik errazena.

```php
$mail_settings['admin_backend'] = 'smtp';

$smtp_settings['host'] = 'mail.example.org';
$smtp_settings['port'] = 587;
$smtp_settings['auth'] = true;
$smtp_settings['secure'] = 'tls';
$smtp_settings['username'] = 'mrbs@example.org';
$smtp_settings['password'] = 'replace-this-password';
```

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

Erreserba berrietarako, aldatutako eta ezabatutako erreserbarako mezuak modu independentean gai ditzakezu.

## Mezuaren edukia

Mezuek honako hauek izan ditzakete:

- erreserbaren xehetasunak;
- HTML formatua; eta
- iCalendar eranskin bat.

Kontuan hartu pribatutasuna xehetasun guztiak sartu aurretik. Posta elektronikoak aplikazioaren sarbide-kontrolaren muga uzten du.

## Garraioaren segurtasuna

Mantendu parekoen eta ostalari-izenen egiaztapena gaituta SMTP TLS:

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
- area eta gela administratzaileen entrega;
- HTML eta testu arrunten errendatzea;
- iCalendar eranskinaren portaera; eta
- posta-zerbitzariak mezu bat iristen ez denean erregistratzen du.

Gaitu `$mail_settings['debug']` aldi baterako soilik eta ziurtatu arazketa-irteerak ezin dituela kredentzialak erakutsi erabiltzaileei.