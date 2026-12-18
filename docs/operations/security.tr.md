# Güvenlik

Sistemin güvenliği web sunucusuna, PHP'ye, veritabanına, MRBS yapılandırmasına ve seçilen kimlik sağlayıcısına bağlıdır.

## Yazılımı güncel tutun

Takvim içe aktarılırken MRBS, XSS saldırılarını önlemek için dosya adlarını görüntülemeden önce kodlar.

[GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp) · [MRBS 1.13.3 sürüm notları](../reference/release-notes.md) · [`SECURITY.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/SECURITY.md)

PHP veritabanını, web sunucusunu ve işletim sistemini desteklenen satıcı yaşam döngüleri dahilinde tutun.

## Yapılandırmayı ve taşımayı koruyun

- HTTPS üzerinden MRBS servis yapın.
- Erişimi `config.inc.php` ile kısıtlayın.
- Veritabanını, SMTP, LDAP ve API kimlik bilgilerini kaynak kontrolünün dışında tutun.
- TLS eşleri ve ana bilgisayar adlarını doğrulayın.
- Şüphelenilen maruziyet sonrasında kimlik bilgilerini döndürün.

## Veritabanı ayrıcalıkları

Uygulamaya özel bir veritabanı hesabı kullanın ve yalnızca gereken ayrıcalıkları verin. İşletim açısından uygunsa yükseltmelerde şema değişiklikleri için ayrı bir hesap kullanın.

Yedeklemeler rezervasyon ve kullanıcı verilerini içerir ve üretim veritabanıyla aynı korumayı gerektirir.

## Genel erişim

Oturumu kapatma davranışını açıkça inceleyin:

- rezervasyon ayrıntılarının görünürlüğü;
- özel rezervasyonlar;
- arama ve kamuya açık raporlar;
- kiosk modu;
- takvim dışa aktarımları; Ve
- kayıt adları.

Tüm erişimin bir oturum gerektirmesi gerektiğinde `$auth['deny_public_access']` kullanın.

## Kurulum dosyaları

Web sunucusu aracılığıyla test yardımcı programlarını, SQL komut dosyalarını, yedeklemeleri, günlükleri veya yapılandırma kopyalarını açığa çıkarmayın. `testdata.php` gibi dosyalar test amaçlıdır ve herkesin erişimine açık kalmamalıdır.

## Günlüğe kaydetme

Kimlik bilgileri veya özel rezervasyon içeriği olmadan operasyonel hataları kaydedin. Kimlik bilgisi günlüğü varsayılan olarak devre dışıdır ve devre dışı kalmalıdır:

```php
$auth['log_credentials'] = false;
```

## Rutin inceleme

Düzenli olarak gözden geçirin:

- yönetici hesapları;
- alan ve oda yöneticisi iletişim bilgileri;
- kamuya açık rapor anahtarları;
- kimlik sağlayıcı sırları;
- yedekleme restorasyonu;
- bağımlılık ve sürüm güncellemeleri; Ve
- Beklenmedik erişim için web ve uygulama günlükleri.
