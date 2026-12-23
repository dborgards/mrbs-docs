# Catatan rilis MRBS 1.14.2

[Peningkatan versi](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

## [1.14.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.2) · 2026-12-23

- [Sesi berbasis cookie](../operations/upgrading.md#cookie-upgrade) · MRBS mengabaikan kunci penandatanganan lama yang diketahui umum dan secara bawaan mengikat sesi berbasis cookie ke alamat IP klien.
- Setiap sesi berbasis cookie mempertahankan waktu kedaluwarsanya sendiri. Menyimpan sesi tidak lagi menambah baris pada tabel `variables`.
- [Multisite](../operations/multisite.md) · Masukkan satu nama direktori untuk `site`. MRBS mengembalikan HTTP 403 untuk `.`, `..`, atau nama yang memuat `/`, `\`, atau bita nol.
- [`$auth['log_credentials']`](../operations/security.md#credentials) · Secara bawaan, MRBS menyamarkan nama pengguna, kata sandi, kunci penyetelan ulang kata sandi, dan kunci laporan dalam data GET dan POST di log kesalahan.

## [1.14.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.1) · 2026-12-23

- [Mengimpor kalender melalui URL](../operations/upgrading.md#calendar-url) · Gunakan URL HTTP atau HTTPS tujuan akhir. Nama host harus mengarah hanya ke alamat IP publik dan server web harus dapat menjangkau host secara langsung. MRBS tidak mengikuti pengalihan.
- MRBS memblokir pengalihan ke situs lain melalui tautan masuk yang dimanipulasi.
- Administrator pengguna tidak dapat menyunting akun dengan tingkat akses yang lebih tinggi dari tingkat aksesnya sendiri.
- MRBS memeriksa izin untuk menyunting pemesanan asli sebelum mengirimkan rinciannya melalui email. Jika perubahan dibatalkan, notifikasi dalam antrean dihapus.
- [`$vocab_override`](../admin-guide/text-and-translations.md#calendar-messages) · Pesan impor untuk area baru, ruangan baru, dan jumlah acara kini menggunakan MessageFormatter. Sintaks apostrof ICU juga berfungsi tanpa `intl`.

## [1.14.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.0) · 2026-12-20

- Versi ini memperbaiki celah XSS pada pesan impor kalender dan tampilan cetak DataTables.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)
- Metode [`config`](../authentication/index.md) tidak lagi menyertakan akun contoh. Tentukan pengguna Anda sendiri di `$auth['user']` dalam berkas `config.inc.php`.
  [GHSA-jvcm-rprf-v8w7](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-jvcm-rprf-v8w7)
- Secara default, autentikasi [LDAP](../authentication/ldap.md) dengan kata sandi memerlukan LDAPS atau StartTLS. Jika StartTLS gagal, koneksi selalu ditolak.
  [GHSA-hrcp-5jwx-32hx](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-hrcp-5jwx-32hx) · [GHSA-xggv-4m88-cf5m](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-xggv-4m88-cf5m)
- Secara default, [POP3](../authentication/external.md#pop3) dengan USER/PASS memerlukan koneksi terenkripsi.
  [GHSA-956r-34r9-jw6q](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-956r-34r9-jw6q) · [GHSA-42hc-9jg8-4w97](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42hc-9jg8-4w97)
- Secara default, [SMTP](../admin-guide/email.md) dengan autentikasi memerlukan TLS. Jika `$smtp_settings['secure']` kosong, STARTTLS digunakan.
  [GHSA-4f28-36q2-hxv8](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-4f28-36q2-hxv8)
- Hapus semua salinan lama `checklang.php` dari direktori web. Jalankan [`check_language.php`](../admin-guide/text-and-translations.md) pada salinan uji. Hanya administrator yang tercantum di `$auth['check_language_users']` yang dapat mengaksesnya.
  [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)
- Docker · `MRBS_CHECK_LANGUAGE_USERS` → `$auth['check_language_users']`
- Pesan tentang batas pemesanan, jumlah pendaftar, dan pengaturan ulang kata sandi kini menggunakan MessageFormatter. Pola `sprintf` lama di `$vocab_override` tetap berfungsi, tetapi memicu peringatan sintaks usang saat menerima nilai bernama.
- Simpan `$db_login` dan `$db_password` dalam berkas di luar direktori akar web. Muat berkas tersebut dari [`config.inc.php`](../admin-guide/config-file.md) menggunakan jalur absolut.
- Guzzle 7.19.1 · Promises 2.6.2 · PSR-7 2.13.8

## [1.13.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.3) · 2026-12-12

- Saat mengimpor kalender, MRBS mengodekan nama berkas sebelum menampilkannya untuk mencegah XSS. [GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp)
- Transaksi basis data mencegah dua permintaan serentak memesan ruangan yang sama pada waktu yang sama.
- Formulir memeriksa kembali durasi maksimum saat jenis pemesanan berubah. Atur pengecualian untuk jam dan periode secara terpisah.
- Nama ruangan dapat diubah kembali di PostgreSQL. Pesan kesalahan area menampilkan karakter khusus dengan benar. [#4097](https://github.com/meeting-room-booking-system/mrbs-code/issues/4097)
- PHPMailer 7.5.0 · DataTables 3.1.6 · Buttons 4.1.4

## [1.13.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.2) · 2026-11-28

- NetWare (`nw`) · [GHSA-r36v-wm3p-29q6](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r36v-wm3p-29q6)
- POP3 · [GHSA-r4hh-fv49-vh6c](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r4hh-fv49-vh6c)
- Untuk `ext` dan `nw`, gunakan larik untuk argumen yang berisi spasi. String dipisah pada spasi meskipun diapit tanda kutip.
- Hapus `$clipped`. Tampilan bulanan tetap menggunakan `$clipped_month`.

## [1.13.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.1) · 2026-11-21

- MessageFormatter · [Pertahankan penanda format](../admin-guide/text-and-translations.md)
- [`$auth['session_php']['use_internal_php_handler']`](../admin-guide/config-file.md)

## [1.13.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.0) · 2026-11-12

- Untuk `db`, atur `$url_base` ke URL publik lengkap dengan protokol, host, dan jalur agar pengguna dapat mengatur ulang kata sandi. Jika tidak, tautan disembunyikan dan permintaan kembali ke halaman masuk. [GHSA-73cv-hx7f-9v27](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-73cv-hx7f-9v27)
- Ekspor CSV menambahkan apostrof sebelum teks yang diawali `=`, `+`, `-`, `@`, `TAB`, `CR`. Angka tidak berubah. [GHSA-9rvp-v4ff-wpwr](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-9rvp-v4ff-wpwr)
- Hanya administrator pemesanan yang dapat meminta informasi tambahan. Pengguna biasa hanya dapat mengirim pengingat untuk pemesanan sendiri. [GHSA-rgxh-mqpj-353h](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rgxh-mqpj-353h)
- LDAP · `ldap_escape()` · [GHSA-r543-f38c-cq6v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r543-f38c-cq6v)

## [1.12.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.12.3) · 2026-11-07

- `ext` · [GHSA-m25x-gcj8-36f9](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-m25x-gcj8-36f9)
- XSS · [GHSA-5wqw-q7gh-j65v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-5wqw-q7gh-j65v)
- [`$auth['db']['unique_email']`](../authentication/database.md)
- [`$auth['session_php']['user_refresh_interval']`](../admin-guide/config-file.md)
