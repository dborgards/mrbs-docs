# E-posta bildirimleri

Bir rezervasyon değiştiğinde MRBS yöneticilere, oda sorumlularına, rezervasyonu oluşturan kişiye ve diğer alıcılara bildirim gönderebilir.

## Gönderim yöntemini seçin

MRBS 1.14.2 e-postayı PHP mail, Sendmail, qmail veya SMTP üzerinden gönderebilir. SMTP genellikle sorun gidermesi ve güvenli yapılandırması en kolay seçenektir.

```php
$mail_settings['admin_backend'] = 'smtp';

$smtp_settings['host'] = 'mail.example.org';
$smtp_settings['port'] = 587;
$smtp_settings['auth'] = true;
$smtp_settings['secure'] = 'tls';
$smtp_settings['username'] = 'mrbs@example.org';
$smtp_settings['password'] = 'replace-this-password';
```

Kimlik doğrulamalı SMTP varsayılan olarak TLS gerektirir. `$smtp_settings['secure']` boşsa STARTTLS kullanılır.

Posta kimlik bilgilerini yayınlamayın.

## Göndereni ve alıcıları yapılandırma

Geçerli bir gönderen adresi belirleyin ve hangi rollerin mesajları alacağına karar verin:

```php
$mail_settings['from'] = 'mrbs@example.org';
$mail_settings['recipients'] = 'facilities@example.org';

$mail_settings['admin_on_bookings'] = true;
$mail_settings['area_admin_on_bookings'] = true;
$mail_settings['room_admin_on_bookings'] = true;
$mail_settings['booker'] = true;
```

Yeni, değiştirilmiş ve silinmiş rezervasyonlar için mesajları bağımsız olarak etkinleştirebilirsiniz.

MRBS, ayrıntıları e-postayla göndermeden önce asıl rezervasyonu düzenleme yetkisini kontrol eder. Değişiklik geri alınırsa bekleyen bildirimleri siler.

## Mesaj içeriği

Mesajlar şunları içerebilir:

- rezervasyon detayları;
- HTML biçimlendirmesi; Ve
- bir iCalendar eki.

Tüm ayrıntıları eklemeden önce gizliliği göz önünde bulundurun. E-posta, uygulamanın erişim kontrolü sınırlarını terk eder.

## Taşıma güvenliği

SMTP TLS için eş ve ana bilgisayar adı doğrulamasını etkin tutun:

```php
$smtp_settings['ssl_verify_peer'] = true;
$smtp_settings['ssl_verify_peer_name'] = true;
$smtp_settings['ssl_allow_self_signed'] = false;
```

Doğrulamayı devre dışı bırakmak yerine doğru sertifika yetkilisini yükleyin.

## Test bildirimleri

Test rezervasyonunu oluşturun, değiştirin ve silin. Kontrol etmek:

- gönderen ve yanıt adresleri;
- amaçlanan Kime ve Bilgi alıcıları;
- alan ve oda yöneticisi teslimatı;
- HTML ve düz metin oluşturma;
- iCalendar ekleme davranışı; Ve
- posta sunucusu bir mesaj gelmediğinde günlüğe kaydeder.

`$mail_settings['debug']` seçeneğini yalnızca geçici olarak etkinleştirin ve hata ayıklama çıktısının kimlik bilgilerini kullanıcılara gösteremeyeceğinden emin olun.

[Şifre sıfırlama](../authentication/database.md) · `$url_base`
