# MRBS 1.14.2 sürüm notları

[Yükseltme](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

## [1.14.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.2) · 2026-12-23

- [Çerez tabanlı oturumlar](../operations/upgrading.md#cookie-upgrade) · MRBS herkesçe bilinen eski imzalama anahtarını yok sayar ve çerez tabanlı oturumları varsayılan olarak istemcinin IP adresine bağlar.
- Her çerez tabanlı oturum kendi sona erme zamanını korur. Oturumu kaydetmek artık `variables` tablosuna satır eklemez.
- [Multisite](../operations/multisite.md) · `site` için tek bir dizin adı girin. MRBS, `.` ve `..` değerleri veya `/`, `\` ya da boş bayt içeren adlar için HTTP 403 döndürür.
- [`$auth['log_credentials']`](../operations/security.md#credentials) · MRBS varsayılan olarak hata günlüğündeki GET ve POST verilerinde kullanıcı adlarını, parolaları, parola sıfırlama ve rapor anahtarlarını maskeler.

## [1.14.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.1) · 2026-12-23

- [URL ile takvim içe aktarma](../operations/upgrading.md#calendar-url) · Nihai HTTP veya HTTPS URL'sini kullanın. Ana bilgisayar adı yalnızca genel IP adreslerine çözümlenmeli ve web sunucusu hedefe doğrudan erişebilmelidir. MRBS yönlendirmeleri izlemez.
- MRBS, değiştirilmiş oturum açma bağlantıları üzerinden başka sitelere yönlendirmeleri engeller.
- Kullanıcı yöneticileri kendi erişim düzeylerinden daha yüksek düzeydeki hesapları düzenleyemez.
- MRBS, ayrıntıları e-postayla göndermeden önce asıl rezervasyonu düzenleme yetkisini kontrol eder. Değişiklik geri alınırsa bekleyen bildirimleri siler.
- [`$vocab_override`](../admin-guide/text-and-translations.md#calendar-messages) · Yeni alanlara, odalara ve etkinlik sayılarına ilişkin içe aktarma iletileri artık MessageFormatter kullanıyor. ICU kesme işareti sözdizimi `intl` olmadan da çalışıyor.

## [1.14.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.0) · 2026-12-20

- Bu sürüm, takvim içe aktarma iletilerindeki ve DataTables yazdırma görünümündeki XSS açıklarını giderir.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)
- [`config`](../authentication/index.md) yöntemi artık örnek hesap içermez. Kendi kullanıcılarınızı `config.inc.php` dosyasında `$auth['user']` ile tanımlayın.
  [GHSA-jvcm-rprf-v8w7](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-jvcm-rprf-v8w7)
- Parolayla [LDAP](../authentication/ldap.md) kimlik doğrulaması varsayılan olarak LDAPS veya StartTLS gerektirir. StartTLS başarısız olursa bağlantı her zaman reddedilir.
  [GHSA-hrcp-5jwx-32hx](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-hrcp-5jwx-32hx) · [GHSA-xggv-4m88-cf5m](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-xggv-4m88-cf5m)
- [POP3](../authentication/external.md#pop3) USER/PASS işlemi varsayılan olarak şifreli bağlantı gerektirir.
  [GHSA-956r-34r9-jw6q](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-956r-34r9-jw6q) · [GHSA-42hc-9jg8-4w97](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42hc-9jg8-4w97)
- Kimlik doğrulamalı [SMTP](../admin-guide/email.md) varsayılan olarak TLS gerektirir. `$smtp_settings['secure']` boşsa STARTTLS kullanılır.
  [GHSA-4f28-36q2-hxv8](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-4f28-36q2-hxv8)
- Web dizinindeki eski `checklang.php` kopyalarını kaldırın. [`check_language.php`](../admin-guide/text-and-translations.md) dosyasını bir test kopyasında çalıştırın. Yalnızca `$auth['check_language_users']` listesinde yer alan yöneticiler erişebilir.
  [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)
- Docker · `MRBS_CHECK_LANGUAGE_USERS` → `$auth['check_language_users']`
- Rezervasyon sınırları, kayıtlı kişi sayısı ve parola sıfırlama iletileri artık MessageFormatter kullanır. `$vocab_override` içindeki eski `sprintf` kalıpları çalışmaya devam eder, ancak adlandırılmış değerlerde eski söz dizimi uyarısı verilir.
- `$db_login` ve `$db_password` değerlerini web kök dizininin dışındaki bir dosyada saklayın. Dosyayı [`config.inc.php`](../admin-guide/config-file.md) içinden mutlak yol kullanarak yükleyin.
- Guzzle 7.19.1 · Promises 2.6.2 · PSR-7 2.13.8

## [1.13.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.3) · 2026-12-12

- Takvim içe aktarılırken MRBS, XSS saldırılarını önlemek için dosya adlarını görüntülemeden önce kodlar. [GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp)
- Veritabanı işlemi, eşzamanlı isteklerin aynı salonu aynı saatte iki kez ayırtmasını önler.
- Rezervasyon türü değiştiğinde form azami süreyi yeniden denetler. Saat ve dönem istisnalarını ayrı ayrı ayarlayın.
- PostgreSQL ile salon adları yeniden değiştirilebiliyor. Alan hatalarında özel karakterler doğru gösteriliyor. [#4097](https://github.com/meeting-room-booking-system/mrbs-code/issues/4097)
- PHPMailer 7.5.0 · DataTables 3.1.6 · Buttons 4.1.4

## [1.13.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.2) · 2026-11-28

- NetWare (`nw`) · [GHSA-r36v-wm3p-29q6](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r36v-wm3p-29q6)
- POP3 · [GHSA-r4hh-fv49-vh6c](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r4hh-fv49-vh6c)
- `ext` ve `nw` için boşluk içeren bağımsız değişkenleri dizi olarak iletin. Metinler tırnak içinde bile boşluklardan bölünür.
- `$clipped` ayarını kaldırın. Aylık görünüm hâlâ `$clipped_month` ayarını kullanır.

## [1.13.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.1) · 2026-11-21

- MessageFormatter · [İkame işaretlerini koru](../admin-guide/text-and-translations.md)
- [`$auth['session_php']['use_internal_php_handler']`](../admin-guide/config-file.md)

## [1.13.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.0) · 2026-11-12

- `db` ile parola sıfırlamak için `$url_base` değerine protokol, sunucu adı ve yolu içeren tam genel URL’yi girin. Aksi halde bağlantı gizlenir ve istekler giriş sayfasına yönlendirilir. [GHSA-73cv-hx7f-9v27](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-73cv-hx7f-9v27)
- CSV dışa aktarımı `=`, `+`, `-`, `@`, `TAB`, `CR` ile başlayan metinlerin başına tek tırnak ekler. Sayılar değişmez. [GHSA-9rvp-v4ff-wpwr](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-9rvp-v4ff-wpwr)
- Yalnızca rezervasyon yöneticileri ek bilgi isteyebilir. Normal kullanıcılar yalnızca kendi rezervasyonları için hatırlatma gönderebilir. [GHSA-rgxh-mqpj-353h](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rgxh-mqpj-353h)
- LDAP · `ldap_escape()` · [GHSA-r543-f38c-cq6v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r543-f38c-cq6v)

## [1.12.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.12.3) · 2026-11-07

- `ext` · [GHSA-m25x-gcj8-36f9](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-m25x-gcj8-36f9)
- XSS · [GHSA-5wqw-q7gh-j65v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-5wqw-q7gh-j65v)
- [`$auth['db']['unique_email']`](../authentication/database.md)
- [`$auth['session_php']['user_refresh_interval']`](../admin-guide/config-file.md)
