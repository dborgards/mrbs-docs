# Referensi konfigurasi

Halaman ini memetakan tugas umum ke grup pengaturan yang relevan di MRBS 1.12.2. Default resmi dan komentar mendetail tetap ada di `web/systemdefaults.inc.php` dan `web/areadefaults.inc.php` dari rilis 1.12.2.

## Pengaturan inti

| Tugas | Pengaturan |
| --- | --- |
| Atur zona waktu instalasi | `$timezone` |
| Pilih MySQL atau PostgreSQL | `$dbsys` |
| Konfigurasikan akses basis data | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Ubah awalan tabel | `$db_tbl_prefix` |
| Tetapkan perilaku URL dasar | `$url_base` dan pengaturan URL terkait |
| Aktifkan multisitus | `$multisite` |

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
