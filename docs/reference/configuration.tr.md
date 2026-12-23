# Yapılandırma referansı

Bu sayfa, sık yapılan işleri MRBS 1.14.2'deki ilgili ayar gruplarıyla eşleştirir. Resmî varsayılan değerler ve ayrıntılı açıklamalar 1.14.2 sürümündeki `web/systemdefaults.inc.php` ve `web/areadefaults.inc.php` dosyalarındadır.

## Temel ayarlar

| Görev | Ayar |
| --- | --- |
| Kurulum saat dilimini ayarlayın | `$timezone` |
| MySQL veya PostgreSQL'yi seçin | `$dbsys` |
| Veritabanı erişimini yapılandırma | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Tablo önekini değiştir | `$db_tbl_prefix` |
| Temel URL davranışını ayarlayın | `$url_base` ve ilgili URL ayarları |
| Çoklu siteyi etkinleştir | `$multisite` |
| OPcache | `$debug_opcache_reset = false` (`$debug`) |

[Şifre sıfırlama](../authentication/database.md)

`db` ile parola sıfırlamak için `$url_base` değerine protokol, sunucu adı ve yolu içeren tam genel URL’yi girin. Aksi halde bağlantı gizlenir ve istekler giriş sayfasına yönlendirilir.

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
| ICU / `strftime` | `$force_strftime = false` |

`$clipped` ayarını kaldırın. Aylık görünüm hâlâ `$clipped_month` ayarını kullanır.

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
| `auth_basic` | `$auth['auth_basic']['passwd_file']` |
| `ext`, `nw` | `$auth['prog']`, `$auth['params']` |
| `db` | `$auth['db']['unique_email'] = false` |
| `db` · Şifre sıfırlama | `$auth['db']['reset_key_expiry'] = 86400` |
| `php` | `$auth['session_php']['user_refresh_interval'] = 86400` |
| `php` | `$auth['session_php']['use_internal_php_handler'] = false` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['secret'] = ''` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['include_ip'] = true` |
| [GET / POST](../operations/security.md#credentials) | `$auth['log_credentials'] = false` |
| [`config`](../authentication/index.md) | `$auth['user'] = []` |
| [LDAP](../authentication/ldap.md) | `$ldap_host`, `$ldap_tls`, `$ldap_allow_insecure_auth = false` |
| [POP3](../authentication/external.md) | `$pop3_host`, `$pop3_port`, `$pop3_allow_insecure_auth = false` |
| [`check_language.php`](../admin-guide/text-and-translations.md) | `$auth['check_language_users'] = []`, `MRBS_CHECK_LANGUAGE_USERS` (Docker) |

24 saatten sonraki ilk istek profili yeniler. Aralık 0 olursa yenileme kapanır. Dahili PHP işleyicisi kullanılırken MRBS oturum verilerini şifrelemez.

## E-posta

| Görev | Ayar |
| --- | --- |
| Gönderim yöntemini seçin | `$mail_settings['admin_backend']` |
| Gönderen | `$mail_settings['from']` |
| Varsayılan alıcılar | `$mail_settings['recipients']` |
| Rezervasyon etkinlikleri | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP bağlantı | `$smtp_settings` |
| [SMTP](../admin-guide/email.md) | `$smtp_settings['secure']`, `$smtp_settings['allow_insecure_auth'] = false` |
| iCalendar'ı ekleyin | `$mail_settings['icalendar']` |

## Raporlar ve dışa aktarma

| Görev | Ayar |
| --- | --- |
| Varsayılan rapor aralığı | `$default_report_days` |
| CSV ayırıcıları ve kodlama | `$csv_*` ayarlar |
| Genel rapor anahtarları | `$report_keys_enabled`, `$report_keys` |
| Ortak alan/oda izin verilenler listesi | `$report_open_areas`, `$report_open_rooms` |
| `report.php` · GET | `$report_unauthenticated_get_enabled = false` |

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

[Rezervasyon politikaları](../admin-guide/booking-policies.md) · `$exempt_types`
