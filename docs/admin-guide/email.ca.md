# Notificacions per correu electrònic

MRBS pot notificar als administradors, als contactes de les sales, als creadors de reserves i a altres destinataris quan canviïn les reserves.

## Trieu un backend

MRBS 1.12.2 admet correu PHP, Sendmail, qmail i backends SMTP. SMTP sol ser l'opció més fàcil de diagnosticar i assegurar.

```php
$mail_settings['admin_backend'] = 'smtp';

$smtp_settings['host'] = 'mail.example.org';
$smtp_settings['port'] = 587;
$smtp_settings['auth'] = true;
$smtp_settings['secure'] = 'tls';
$smtp_settings['username'] = 'mrbs@example.org';
$smtp_settings['password'] = 'replace-this-password';
```

No publiqueu credencials de correu.

## Configura el remitent i els destinataris

Establiu una adreça de remitent vàlida i decidiu quins rols reben missatges:

```php
$mail_settings['from'] = 'mrbs@example.org';
$mail_settings['recipients'] = 'facilities@example.org';

$mail_settings['admin_on_bookings'] = true;
$mail_settings['area_admin_on_bookings'] = true;
$mail_settings['room_admin_on_bookings'] = true;
$mail_settings['booker'] = true;
```

Pots activar missatges de manera independent per a reserves noves, modificades i suprimides.

## Contingut del missatge

Els missatges poden incloure:

- detalls de la reserva;
- format HTML; i
- un fitxer adjunt iCalendar.

Considereu la privadesa abans d'incloure tots els detalls. El correu electrònic surt del límit de control d'accés de l'aplicació.

## Seguretat del transport

Mantenir activada la verificació del nom d'amfitrió i d'igual per a SMTP TLS:

```php
$smtp_settings['ssl_verify_peer'] = true;
$smtp_settings['ssl_verify_peer_name'] = true;
$smtp_settings['ssl_allow_self_signed'] = false;
```

Instal·leu l'autoritat de certificació correcta en lloc de desactivar la verificació.

## Notificacions de prova

Creeu, canvieu i suprimiu una reserva de prova. Comprovar:

- adreces del remitent i de resposta;
- destinats A i Cc destinats;
- lliurament d'administrador d'àrea i sala;
- Representació HTML i text pla;
- Comportament dels fitxers adjunts iCalendar; i
- el servidor de correu registra quan no arriba un missatge.

Activa `$mail_settings['debug']` només temporalment i assegureu-vos que la sortida de depuració no pugui exposar les credencials als usuaris.