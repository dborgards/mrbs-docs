# Rujukan konfigurasi

Halaman ini memetakan tugas biasa kepada kumpulan tetapan yang berkaitan dalam MRBS 1.12.2. Tetapan lalai berwibawa dan ulasan terperinci kekal dalam `web/systemdefaults.inc.php` dan `web/areadefaults.inc.php` daripada keluaran 1.12.2.

## Tetapan teras

| Tugasan | Tetapan |
| --- | --- |
| Tetapkan zon waktu pemasangan | `$timezone` |
| Pilih MySQL atau PostgreSQL | `$dbsys` |
| Konfigurasikan akses pangkalan data | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Tukar awalan jadual | `$db_tbl_prefix` |
| Tetapkan gelagat URL asas | `$url_base` dan tetapan URL yang berkaitan |
| Dayakan berbilang tapak | `$multisite` |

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

## E-mel

| Tugasan | Tetapan |
| --- | --- |
| Pilih kaedah penghantaran | `$mail_settings['admin_backend']` |
| penghantar | `$mail_settings['from']` |
| Penerima lalai | `$mail_settings['recipients']` |
| Tempahan acara | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP sambungan | `$smtp_settings` |
| Lampirkan iCalendar | `$mail_settings['icalendar']` |

## Laporan dan eksport

| Tugasan | Tetapan |
| --- | --- |
| Julat laporan lalai | `$default_report_days` |
| Pemisah dan pengekodan CSV | Tetapan `$csv_*` |
| Kunci laporan awam | `$report_keys_enabled`, `$report_keys` |
| Senarai dibenarkan kawasan/bilik awam | `$report_open_areas`, `$report_open_rooms` |

## Kawasan lalai

`web/areadefaults.inc.php` mengandungi lalai kawasan baharu untuk:

- mod masa atau tempoh;
- resolusi dan waktu buka;
- had pendahuluan dan tempoh;
- had penggunaan;
- privasi;
- kelulusan, peringatan dan pengesahan;
- pendaftaran; dan
- jenis tempahan.

Konfigurasikan kawasan sedia ada melalui antara muka web.
