# E-mailové upozornenia

Pri zmene rezervácie môže MRBS upozorniť správcov, kontaktné osoby miestností, autora rezervácie a ďalších príjemcov.

## Vyberte spôsob odosielania

MRBS 1.14.2 môže odosielať poštu cez PHP mail, Sendmail, qmail alebo SMTP. SMTP sa zvyčajne najľahšie diagnostikuje a bezpečne nastavuje.

```php
$mail_settings['admin_backend'] = 'smtp';

$smtp_settings['host'] = 'mail.example.org';
$smtp_settings['port'] = 587;
$smtp_settings['auth'] = true;
$smtp_settings['secure'] = 'tls';
$smtp_settings['username'] = 'mrbs@example.org';
$smtp_settings['password'] = 'replace-this-password';
```

SMTP s overením predvolene vyžaduje TLS. Ak je `$smtp_settings['secure']` prázdne, použije sa STARTTLS.

Nezverejňujte poštové poverenia.

## Nakonfigurujte odosielateľa a príjemcov

Nastavte platnú adresu odosielateľa a rozhodnite sa, ktoré role budú prijímať správy:

```php
$mail_settings['from'] = 'mrbs@example.org';
$mail_settings['recipients'] = 'facilities@example.org';

$mail_settings['admin_on_bookings'] = true;
$mail_settings['area_admin_on_bookings'] = true;
$mail_settings['room_admin_on_bookings'] = true;
$mail_settings['booker'] = true;
```

Môžete nezávisle povoliť správy pre nové, zmenené a odstránené rezervácie.

Pred odoslaním podrobností e-mailom MRBS overí oprávnenie upraviť pôvodnú rezerváciu. Pri vrátení zmeny zahodí čakajúce oznámenia.

## Obsah správy

Správy môžu zahŕňať:

- podrobnosti o rezervácii;
- HTML formátovanie; a
- prílohu iCalendar.

Pred uvedením úplných podrobností zvážte súkromie. E-mail opúšťa hranicu riadenia prístupu aplikácie.

## Zabezpečenie dopravy

Ponechajte overenie partnera a názvu hostiteľa povolené pre SMTP TLS:

```php
$smtp_settings['ssl_verify_peer'] = true;
$smtp_settings['ssl_verify_peer_name'] = true;
$smtp_settings['ssl_allow_self_signed'] = false;
```

Namiesto zakázania overovania nainštalujte správnu certifikačnú autoritu.

## Testovacie upozornenia

Vytvorte, zmeňte a odstráňte testovaciu rezerváciu. Skontrolujte:

- adresy odosielateľa a odpovede;
- určený príjemcom a príjemcom kópie;
- dodanie správcu oblasti a miestnosti;
- HTML a vykresľovanie obyčajného textu;
- Správanie príloh iCalendar; a
- mail-server protokoluje, keď správa nedorazí.

Povoľte `$mail_settings['debug']` iba dočasne a zabezpečte, aby výstup ladenia nesprístupnil používateľom poverenia.

[Obnovenie hesla](../authentication/database.md) · `$url_base`
