# Rujukan konfigurasi

Halaman ini memetakan tugas biasa kepada kumpulan tetapan yang berkaitan dalam MRBS 1.14.2. Tetapan lalai berwibawa dan ulasan terperinci kekal dalam `web/systemdefaults.inc.php` dan `web/areadefaults.inc.php` daripada keluaran 1.14.2.

## Tetapan teras

| Tugasan | Tetapan |
| --- | --- |
| Tetapkan zon waktu pemasangan | `$timezone` |
| Pilih MySQL atau PostgreSQL | `$dbsys` |
| Konfigurasikan akses pangkalan data | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Tukar awalan jadual | `$db_tbl_prefix` |
| Tetapkan gelagat URL asas | `$url_base` dan tetapan URL yang berkaitan |
| Dayakan berbilang tapak | `$multisite` |
| OPcache | `$debug_opcache_reset = false` (`$debug`) |

[Tetapan semula kata laluan](../authentication/database.md)

Bagi `db`, tetapkan `$url_base` kepada URL awam lengkap dengan protokol, hos dan laluan untuk menetapkan semula kata laluan. Jika tidak, pautan disembunyikan dan permintaan kembali ke halaman log masuk.

## Kalendar dan paparan

| Tugasan | Tetapan |
| --- | --- |
| Paparan lalai | `$default_view` |
| Permulaan minggu | `$weekstarts` |
| Bekerja hari minggu | `$weekdays` |
| Kalendar mini | `$display_mincals` |
| Garis masa | `$show_timeline` |
| Format tarikh dan masa | `$datetime_formats` |
| Mod kiosk | `$kiosk_mode_enabled` |
| ICU / `strftime` | `$force_strftime = false` |

Alih keluar `$clipped`. Paparan bulanan masih menggunakan `$clipped_month`.

## Pengesahan dan akses

| Tugasan | Tetapan |
| --- | --- |
| Pilih pengesahan | `$auth["type"]` |
| Pilih kaedah sesi | `$auth["session"]` |
| Tolak akses log keluar | `$auth['deny_public_access']` |
| Hadkan tempahan kepada pentadbir | `$auth['only_admin_can_book']` |
| Memerlukan pentadbir untuk mematuhi dasar | `$auth['admin_must_obey_policies']` |
| Konfigurasikan LDAP | `$ldap_*` tetapan |
| Konfigurasikan SAML | `$auth['saml']` tetapan |
| `auth_basic` | `$auth['auth_basic']['passwd_file']` |
| `ext`, `nw` | `$auth['prog']`, `$auth['params']` |
| `db` | `$auth['db']['unique_email'] = false` |
| `db` · Tetapan semula kata laluan | `$auth['db']['reset_key_expiry'] = 86400` |
| `php` | `$auth['session_php']['user_refresh_interval'] = 86400` |
| `php` | `$auth['session_php']['use_internal_php_handler'] = false` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['secret'] = ''` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['include_ip'] = true` |
| [GET / POST](../operations/security.md#credentials) | `$auth['log_credentials'] = false` |
| [`config`](../authentication/index.md) | `$auth['user'] = []` |
| [LDAP](../authentication/ldap.md) | `$ldap_host`, `$ldap_tls`, `$ldap_allow_insecure_auth = false` |
| [POP3](../authentication/external.md) | `$pop3_host`, `$pop3_port`, `$pop3_allow_insecure_auth = false` |
| [`check_language.php`](../admin-guide/text-and-translations.md) | `$auth['check_language_users'] = []`, `MRBS_CHECK_LANGUAGE_USERS` (Docker) |

Permintaan pertama selepas 24 jam mengemas kini profil. Selang 0 melumpuhkan semakan ini. Dengan pengendali dalaman PHP, MRBS tidak menyulitkan sesi.

## E-mel

| Tugasan | Tetapan |
| --- | --- |
| Pilih kaedah penghantaran | `$mail_settings['admin_backend']` |
| penghantar | `$mail_settings['from']` |
| Penerima lalai | `$mail_settings['recipients']` |
| Tempahan acara | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP sambungan | `$smtp_settings` |
| [SMTP](../admin-guide/email.md) | `$smtp_settings['secure']`, `$smtp_settings['allow_insecure_auth'] = false` |
| Lampirkan iCalendar | `$mail_settings['icalendar']` |

## Laporan dan eksport

| Tugasan | Tetapan |
| --- | --- |
| Julat laporan lalai | `$default_report_days` |
| Pemisah dan pengekodan CSV | Tetapan `$csv_*` |
| Kunci laporan awam | `$report_keys_enabled`, `$report_keys` |
| Senarai dibenarkan lokasi/bilik awam | `$report_open_areas`, `$report_open_rooms` |
| `report.php` · GET | `$report_unauthenticated_get_enabled = false` |

## Lokasi lalai

`web/areadefaults.inc.php` mengandungi lalai lokasi baharu untuk:

- mod masa atau tempoh;
- resolusi dan waktu buka;
- had pendahuluan dan tempoh;
- had penggunaan;
- privasi;
- kelulusan, peringatan dan pengesahan;
- pendaftaran; dan
- jenis tempahan.

Konfigurasikan lokasi sedia ada melalui antara muka web.

[Polisi tempahan](../admin-guide/booking-policies.md) · `$exempt_types`
