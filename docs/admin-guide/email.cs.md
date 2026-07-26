# Upozornění e-mailem

MRBS může upozornit administrátory, kontakty na místnosti, tvůrce rezervací a další příjemce, když se rezervace změní.

## Vyberte backend

MRBS 1.12.2 podporuje PHP mail, Sendmail, qmail a backendy SMTP. SMTP je obvykle nejjednodušší možností diagnostiky a zabezpečení.

```php
$mail_settings['admin_backend'] = 'smtp';

$smtp_settings['host'] = 'mail.example.org';
$smtp_settings['port'] = 587;
$smtp_settings['auth'] = true;
$smtp_settings['secure'] = 'tls';
$smtp_settings['username'] = 'mrbs@example.org';
$smtp_settings['password'] = 'replace-this-password';
```

Nezveřejňujte poštovní pověření.

## Nakonfigurujte odesílatele a příjemce

Nastavte platnou adresu odesílatele a rozhodněte, které role budou přijímat zprávy:

```php
$mail_settings['from'] = 'mrbs@example.org';
$mail_settings['recipients'] = 'facilities@example.org';

$mail_settings['admin_on_bookings'] = true;
$mail_settings['area_admin_on_bookings'] = true;
$mail_settings['room_admin_on_bookings'] = true;
$mail_settings['booker'] = true;
```

Můžete nezávisle povolit zprávy pro nové, změněné a smazané rezervace.

## Obsah zprávy

Zprávy mohou obsahovat:

- podrobnosti o rezervaci;
- formátování HTML; a
- přílohu iCalendar.

Před uvedením úplných podrobností zvažte soukromí. E-mail opouští hranici řízení přístupu aplikace.

## Zabezpečení dopravy

Ponechte ověření partnera a názvu hostitele povolené pro SMTP TLS:

```php
$smtp_settings['ssl_verify_peer'] = true;
$smtp_settings['ssl_verify_peer_name'] = true;
$smtp_settings['ssl_allow_self_signed'] = false;
```

Místo deaktivace ověřování nainstalujte správnou certifikační autoritu.

## Testovací oznámení

Vytvořte, změňte a odstraňte zkušební rezervaci. Kontrola:

- adresy odesílatele a odpovědi;
- určené příjemcům a příjemcům kopie;
- dodávka správce oblasti a místnosti;
- HTML a vykreslování prostého textu;
- Chování přílohy iCalendar; a
- mail-server protokoluje, když zpráva nedorazí.

Povolte `$mail_settings['debug']` pouze dočasně a zajistěte, aby výstup ladění nemohl odhalit přihlašovací údaje uživatelům.