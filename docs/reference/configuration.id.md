# Referensi konfigurasi

Halaman ini memetakan tugas umum ke grup pengaturan yang relevan di MRBS 1.13.3. Default resmi dan komentar mendetail tetap ada di `web/systemdefaults.inc.php` dan `web/areadefaults.inc.php` dari rilis 1.13.3.

## Pengaturan inti

| Tugas | Pengaturan |
| --- | --- |
| Atur zona waktu instalasi | `$timezone` |
| Pilih MySQL atau PostgreSQL | `$dbsys` |
| Konfigurasikan akses basis data | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Ubah awalan tabel | `$db_tbl_prefix` |
| Tetapkan perilaku URL dasar | `$url_base` dan pengaturan URL terkait |
| Aktifkan multisitus | `$multisite` |
| OPcache | `$debug_opcache_reset = false` (`$debug`) |

[Penyetelan ulang kata sandi](../authentication/database.md)

Untuk `db`, atur `$url_base` ke URL publik lengkap dengan protokol, host, dan jalur agar pengguna dapat mengatur ulang kata sandi. Jika tidak, tautan disembunyikan dan permintaan kembali ke halaman masuk.

## Kalender dan tampilan

| Tugas | Pengaturan |
| --- | --- |
| Tampilan bawaan | `$default_view` |
| Awal minggu | `$weekstarts` |
| Hari kerja | `$weekdays` |
| Kalender mini | `$display_mincals` |
| Garis Waktu | `$show_timeline` |
| Format tanggal dan waktu | `$datetime_formats` |
| Modus kios | `$kiosk_mode_enabled` |
| ICU / `strftime` | `$force_strftime = false` |

Hapus `$clipped`. Tampilan bulanan tetap menggunakan `$clipped_month`.

## Autentikasi dan akses

| Tugas | Pengaturan |
| --- | --- |
| Pilih autentikasi | `$auth["type"]` |
| Pilih metode sesi | `$auth["session"]` |
| Tolak akses keluar | `$auth['deny_public_access']` |
| Batasi pemesanan untuk admin | `$auth['only_admin_can_book']` |
| Mewajibkan admin untuk mematuhi kebijakan | `$auth['admin_must_obey_policies']` |
| Konfigurasikan LDAP | `$ldap_*` pengaturan |
| Konfigurasikan SAML | `$auth['saml']` pengaturan |
| `auth_basic` | `$auth['auth_basic']['passwd_file']` |
| `ext`, `nw` | `$auth['prog']`, `$auth['params']` |
| `db` | `$auth['db']['unique_email'] = false` |
| `db` · Penyetelan ulang kata sandi | `$auth['db']['reset_key_expiry'] = 86400` |
| `php` | `$auth['session_php']['user_refresh_interval'] = 86400` |
| `php` | `$auth['session_php']['use_internal_php_handler'] = false` |

Permintaan pertama setelah 24 jam memperbarui profil. Interval 0 menonaktifkannya. Dengan pengelola internal PHP, MRBS tidak mengenkripsi data sesi.

## Surel

| Tugas | Pengaturan |
| --- | --- |
| Pilih metode pengiriman | `$mail_settings['admin_backend']` |
| Pengirim | `$mail_settings['from']` |
| Penerima bawaan | `$mail_settings['recipients']` |
| Acara pemesanan | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP koneksi | `$smtp_settings` |
| Lampirkan iCalendar | `$mail_settings['icalendar']` |

## Laporan dan ekspor

| Tugas | Pengaturan |
| --- | --- |
| Rentang laporan default | `$default_report_days` |
| Pemisah dan pengkodean CSV | `$csv_*` pengaturan |
| Kunci laporan publik | `$report_keys_enabled`, `$report_keys` |
| Daftar izin area/ruangan publik | `$report_open_areas`, `$report_open_rooms` |
| `report.php` · GET | `$report_unauthenticated_get_enabled = false` |

## Default wilayah

`web/areadefaults.inc.php` berisi default area baru untuk:

- mode waktu atau periode;
- resolusi dan jam buka;
- batas muka dan durasi;
- batas penggunaan;
- privasi;
- persetujuan, pengingat, dan konfirmasi;
- pendaftaran; dan
- jenis pemesanan.

Konfigurasikan area yang ada melalui antarmuka web.

[Kebijakan pemesanan](../admin-guide/booking-policies.md) · `$exempt_types`
