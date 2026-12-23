# Güvenlik

Sistemin güvenliği web sunucusuna, PHP'ye, veritabanına, MRBS yapılandırmasına ve seçilen kimlik sağlayıcısına bağlıdır.

## Yazılımı güncel tutun

- **1.14.2** · MRBS herkesçe bilinen eski imzalama anahtarını yok sayar ve çerez tabanlı oturumları varsayılan olarak istemcinin IP adresine bağlar.
- **1.14.1** · MRBS, değiştirilmiş oturum açma bağlantıları üzerinden başka sitelere yönlendirmeleri engeller.
- **1.14.0** · Bu sürüm, takvim içe aktarma iletilerindeki ve DataTables yazdırma görünümündeki XSS açıklarını giderir.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)

!!! warning

    Web dizinindeki eski `checklang.php` kopyalarını kaldırın.
    [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)

[1.14.0 / 1.14.1 → 1.14.2](upgrading.md) · [MRBS 1.14.2 sürüm notları](../reference/release-notes.md) · [`SECURITY.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/SECURITY.md)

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
{: #credentials }

```php
$auth['log_credentials'] = false;
```

MRBS varsayılan olarak hata günlüğündeki GET ve POST verilerinde kullanıcı adlarını, parolaları, parola sıfırlama ve rapor anahtarlarını maskeler.

## Rutin inceleme

Düzenli olarak gözden geçirin:

- yönetici hesapları;
- alan ve oda yöneticisi iletişim bilgileri;
- kamuya açık rapor anahtarları;
- kimlik sağlayıcı sırları;
- yedekleme restorasyonu;
- bağımlılık ve sürüm güncellemeleri; Ve
- Beklenmedik erişim için web ve uygulama günlükleri.
