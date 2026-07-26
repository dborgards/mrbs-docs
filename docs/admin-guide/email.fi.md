# Sähköposti-ilmoitukset

MRBS voi ilmoittaa järjestelmänvalvojille, huoneiden yhteyshenkilöille, varausten tekijöille ja muille vastaanottajille, kun varaukset muuttuvat.

## Valitse taustaohjelma

MRBS 1.12.2 tukee PHP mail-, Sendmail-, qmail- ja SMTP-taustaohjelmia. SMTP on yleensä helpoin tapa diagnosoida ja suojata.

```php
$mail_settings['admin_backend'] = 'smtp';

$smtp_settings['host'] = 'mail.example.org';
$smtp_settings['port'] = 587;
$smtp_settings['auth'] = true;
$smtp_settings['secure'] = 'tls';
$smtp_settings['username'] = 'mrbs@example.org';
$smtp_settings['password'] = 'replace-this-password';
```

Älä julkaise sähköpostin tunnistetietoja.

## Määritä lähettäjä ja vastaanottajat

Aseta kelvollinen lähettäjän osoite ja päätä, mitkä roolit vastaanottavat viestejä:

```php
$mail_settings['from'] = 'mrbs@example.org';
$mail_settings['recipients'] = 'facilities@example.org';

$mail_settings['admin_on_bookings'] = true;
$mail_settings['area_admin_on_bookings'] = true;
$mail_settings['room_admin_on_bookings'] = true;
$mail_settings['booker'] = true;
```

Voit ottaa itsenäisesti käyttöön viestit uusille, muutetuille ja poistetuille varauksille.

## Viestin sisältö

Viestit voivat sisältää:

- varaustiedot;
- HTML-muotoilu; ja
- iCalendar-liite.

Harkitse yksityisyyttä ennen kuin sisällytät kaikki tiedot. Sähköposti poistuu sovelluksen pääsynvalvontarajasta.

## Kuljetuksen turvallisuus

Pidä vertais- ja isäntänimen vahvistus käytössä SMTP TLS:

```php
$smtp_settings['ssl_verify_peer'] = true;
$smtp_settings['ssl_verify_peer_name'] = true;
$smtp_settings['ssl_allow_self_signed'] = false;
```

Asenna oikea varmenteen myöntäjä sen sijaan, että poistaisit vahvistuksen käytöstä.

## Testiilmoitukset

Luo, muuta ja poista testivaraus. Tarkista:

- lähettäjä- ja vastausosoitteet;
- tarkoitettu vastaanottajille ja kopion vastaanottajille;
- alueen ja huoneen ylläpitäjän toimitus;
- HTML- ja pelkkää tekstin renderöinti;
- iCalendar-liitteiden toiminta; ja
- mail-server kirjaa lokiin, kun viesti ei tule perille.

Ota `$mail_settings['debug']` käyttöön vain väliaikaisesti ja varmista, että virheenkorjaustulos ei paljasta käyttäjätietoja.