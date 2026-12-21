# Yapılandırma

MRBS önce uygulamanın varsayılan değerlerini yükler, ardından kuruluma özgü ayarları uygular.

## Yapılandırma dosyaları

| Dosya | Amaç | Doğrudan düzenlensin mi? |
| --- | --- | --- |
| `config.inc.php` | Siteye özgü ayarlar ve sırlar | Evet |
| `config.inc.php-sample` | Yeni bir konfigürasyon için başlangıç ​​noktası | Kopyala |
| `systemdefaults.inc.php` | Belgelenen uygulama varsayılanları | HAYIR |
| `areadefaults.inc.php` | Yeni oluşturulan alanlar için varsayılanlar | HAYIR |

Bir ayarı değiştirmek için ilgili atamayı varsayılanlar dosyasından `config.inc.php`'ye kopyalayın, ardından kopyalanan değeri değiştirin.

```php
// Copied from systemdefaults.inc.php and overridden for this site.
$default_view = "week";
```

!!! danger "Yapılandırmayı açığa çıkarmayın"

    `config.inc.php` veritabanını ve muhtemelen posta veya kimlik sağlayıcı kimlik bilgilerini içerir. Dosya erişimini kısıtlayın ve asla bir üretim yapılandırmasını taahhüt etmeyin.

## Minimum yapılandırma

Yeni bir kurulum normalde şunları gerektirir:

```php
$timezone = "Europe/Berlin";

$url_base = "https://example.org/mrbs";
$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = "mrbs_";
```

`$db_login` ve `$db_password` değerlerini web kök dizininin dışındaki bir dosyada saklayın. Dosyayı [`config.inc.php`](../getting-started/installation.md) içinden mutlak yol kullanarak yükleyin.

[Şifre sıfırlama](../authentication/database.md) · `db` / `$url_base`

## Sistem ve alan varsayılanları

Sistem varsayılanları, geçersiz kılınmadığı sürece genel olarak uygulanır. Alan varsayılanları yeni alan kayıtlarını başlatır.

Mevcut alanlar için yönetim arayüzünü kullanın. Bu yaygın bir kafa karışıklığı kaynağıdır: Bir alan varsayılanını değiştirmek, mevcut veritabanı kayıtlarını yeniden yazmaz.

## Yerel geçersiz kılmaları organize edin

İlgili geçersiz kılmaları bir arada tutun:

```php
/******************
 * Authentication
 ******************/
$auth["type"] = "db";
$auth["session"] = "php";

/********
 * Email
 ********/
$mail_settings['admin_backend'] = 'smtp';
$smtp_settings['host'] = 'mail.example.org';
```

Belirgin olmayan ayarlar için kısa bir neden ekleyin. Varsayılanlar dosyasının tamamını kopyalamaktan kaçının çünkü bu, gelecekteki yükseltmelerin gözden geçirilmesini zorlaştırır.

## Değişiklikleri güvenle uygulayın

1. Yedekle `config.inc.php`.
2. İlgili bir ayar grubunu değiştirin.
3. PHP sözdizimini kontrol edin:

   ```console
   php -l config.inc.php
   ```

4. Yönetici, normal kullanıcı ve oturumu kapatmış ziyaretçi olarak test edin.
5. Kimlik bilgilerini günlüklerden, ekran görüntülerinden ve sorun raporlarından uzak tutun.

Doğru ayar grubunu bulmak için [konfigürasyon referansı](../reference/configuration.md) tuşunu kullanın. Tam kurulum ve bakım iş akışı için bkz. [`config.inc.php` derinlemesine](config-file.md).
