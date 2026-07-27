# Yapılandırma referansı

Bu sayfa, sık yapılan işleri MRBS 1.12.2'deki ilgili ayar gruplarıyla eşleştirir. Resmî varsayılan değerler ve ayrıntılı açıklamalar 1.12.2 sürümündeki `web/systemdefaults.inc.php` ve `web/areadefaults.inc.php` dosyalarındadır.

## Temel ayarlar

| Görev | Ayar |
| --- | --- |
| Kurulum saat dilimini ayarlayın | `$timezone` |
| MySQL veya PostgreSQL'yi seçin | `$dbsys` |
| Veritabanı erişimini yapılandırma | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Tablo önekini değiştir | `$db_tbl_prefix` |
| Temel URL davranışını ayarlayın | `$url_base` ve ilgili URL ayarları |
| Çoklu siteyi etkinleştir | `$multisite` |

## Takvim ve ekran

| Görev | Ayar |
| --- | --- |
| Varsayılan görünüm | `$default_view` |
| Hafta başlangıcı | `$weekstarts` |
| Hafta içi çalışma | `$weekdays` |
| Mini takvimler | `$display_mincals` |
| Zaman çizelgesi | `$show_timeline` |
| Tarih ve saat biçimleri | `$datetime_formats` |
| Kiosk modu | `$kiosk_mode_enabled` |

## Kimlik doğrulama ve erişim

| Görev | Ayar |
| --- | --- |
| Kimlik doğrulamayı seçin | `$auth["type"]` |
| Oturum yöntemini seçin | `$auth["session"]` |
| Oturum kapalıyken erişimi reddet | `$auth['deny_public_access']` |
| Rezervasyonu yöneticilerle kısıtla | `$auth['only_admin_can_book']` |
| Yöneticilerin politikaya uymasını zorunlu kılın | `$auth['admin_must_obey_policies']` |
| Yapılandır LDAP | `$ldap_*` ayarlar |
| SAML Yapılandır | `$auth['saml']` ayarlar |

## E-posta

| Görev | Ayar |
| --- | --- |
| Gönderim yöntemini seçin | `$mail_settings['admin_backend']` |
| Gönderen | `$mail_settings['from']` |
| Varsayılan alıcılar | `$mail_settings['recipients']` |
| Rezervasyon etkinlikleri | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP bağlantı | `$smtp_settings` |
| iCalendar'ı ekleyin | `$mail_settings['icalendar']` |

## Raporlar ve dışa aktarma

| Görev | Ayar |
| --- | --- |
| Varsayılan rapor aralığı | `$default_report_days` |
| CSV ayırıcıları ve kodlama | `$csv_*` ayarlar |
| Genel rapor anahtarları | `$report_keys_enabled`, `$report_keys` |
| Ortak alan/oda izin verilenler listesi | `$report_open_areas`, `$report_open_rooms` |

## Alan varsayılanları

`web/areadefaults.inc.php` aşağıdakiler için yeni alan varsayılanlarını içerir:

- zaman veya dönem modu;
- çözünürlük ve açılış saatleri;
- avans ve süre sınırları;
- kullanım sınırları;
- mahremiyet;
- onay, hatırlatmalar ve onay;
- kayıt; Ve
- rezervasyon türleri.

Mevcut alanları web arayüzü üzerinden yapılandırın.
