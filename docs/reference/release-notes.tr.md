# MRBS 1.13.3 sürüm notları

[Yükseltme](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/UPGRADE.md)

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
